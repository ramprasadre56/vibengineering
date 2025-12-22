from dataclasses import dataclass
from datetime import datetime

from sqlalchemy import and_, desc
from sqlalchemy.orm import sessionmaker
from storage.database import session_maker
from storage.vibengineering_pr import VibengineeringPR

from vibengineering.core.logger import vibengineering_logger as logger
from vibengineering.integrations.service_types import ProviderType


@dataclass
class VibengineeringPRStore:
    session_maker: sessionmaker

    def insert_pr(self, pr: VibengineeringPR) -> None:
        """
        Insert a new PR or delete and recreate if repo_id and pr_number already exist.
        """
        with self.session_maker() as session:
            # Check if PR already exists
            existing_pr = (
                session.query(VibengineeringPR)
                .filter(
                    VibengineeringPR.repo_id == pr.repo_id,
                    VibengineeringPR.pr_number == pr.pr_number,
                    VibengineeringPR.provider == pr.provider,
                )
                .first()
            )

            if existing_pr:
                # Delete existing PR
                session.delete(existing_pr)
                session.flush()

            session.add(pr)
            session.commit()

    def increment_process_attempts(self, repo_id: str, pr_number: int) -> bool:
        """
        Increment the process attempts counter for a PR.

        Args:
            repo_id: Repository identifier
            pr_number: Pull request number

        Returns:
            True if PR was found and updated, False otherwise
        """
        with self.session_maker() as session:
            pr = (
                session.query(VibengineeringPR)
                .filter(
                    VibengineeringPR.repo_id == repo_id, VibengineeringPR.pr_number == pr_number
                )
                .first()
            )

            if pr:
                pr.process_attempts += 1
                session.merge(pr)
                session.commit()
                return True
            return False

    def update_pr_vibengineering_stats(
        self,
        repo_id: str,
        pr_number: int,
        original_updated_at: datetime,
        vibengineering_helped_author: bool,
        num_vibengineering_commits: int,
        num_vibengineering_review_comments: int,
        num_vibengineering_general_comments: int,
    ) -> bool:
        """
        Update Vibengineering statistics for a PR with row-level locking and timestamp validation.

        Args:
            repo_id: Repository identifier
            pr_number: Pull request number
            original_updated_at: Original updated_at timestamp to check for concurrent modifications
            vibengineering_helped_author: Whether Vibengineering helped the author (1+ commits)
            num_vibengineering_commits: Number of commits by Vibengineering
            num_vibengineering_review_comments: Number of review comments by Vibengineering
            num_vibengineering_general_comments: Number of PR comments (not review comments) by Vibengineering

        Returns:
            True if PR was found and updated, False if not found or timestamp changed
        """
        with self.session_maker() as session:
            # Use row-level locking to prevent concurrent modifications
            pr: VibengineeringPR | None = (
                session.query(VibengineeringPR)
                .filter(
                    VibengineeringPR.repo_id == repo_id, VibengineeringPR.pr_number == pr_number
                )
                .with_for_update()
                .first()
            )

            if not pr:
                # Current PR snapshot is stale
                logger.warning('Did not find PR {pr_number} for repo {repo_id}')
                return False

            # Check if the updated_at timestamp has changed (indicating concurrent modification)
            if pr.updated_at != original_updated_at:
                # Abort transaction - the PR was modified by another process
                session.rollback()
                return False

            # Update the Vibengineering statistics
            pr.vibengineering_helped_author = vibengineering_helped_author
            pr.num_vibengineering_commits = num_vibengineering_commits
            pr.num_vibengineering_review_comments = num_vibengineering_review_comments
            pr.num_vibengineering_general_comments = num_vibengineering_general_comments
            pr.processed = True

            session.merge(pr)
            session.commit()
            return True

    def get_unprocessed_prs(
        self, limit: int = 50, max_retries: int = 3
    ) -> list[VibengineeringPR]:
        """
        Get unprocessed PR entries from the VibengineeringPR table.

        Args:
            limit: Maximum number of PRs to retrieve (default: 50)

        Returns:
            List of VibengineeringPR objects that need processing
        """
        with self.session_maker() as session:
            unprocessed_prs = (
                session.query(VibengineeringPR)
                .filter(
                    and_(
                        ~VibengineeringPR.processed,
                        VibengineeringPR.process_attempts < max_retries,
                        VibengineeringPR.provider == ProviderType.GITHUB.value,
                    )
                )
                .order_by(desc(VibengineeringPR.updated_at))
                .limit(limit)
                .all()
            )

            return unprocessed_prs

    @classmethod
    def get_instance(cls):
        """Get an instance of the VibengineeringPRStore."""
        return VibengineeringPRStore(session_maker)
