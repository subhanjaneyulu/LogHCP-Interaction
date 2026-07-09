from sqlalchemy.orm import Session

from models.interaction import Interaction
from schemas.interaction import InteractionCreate


class InteractionService:

    @staticmethod
    def create_interaction(
        db: Session,
        interaction: InteractionCreate,
    ) -> Interaction:

        new_interaction = Interaction(
            hcp_name=interaction.hcp_name,
            interaction_type=interaction.interaction_type,
            interaction_date=interaction.interaction_date,
            interaction_time=interaction.interaction_time,
            attendees=", ".join(interaction.attendees) if interaction.attendees else None,
            topics_discussed=", ".join(interaction.topics_discussed) if interaction.topics_discussed else None,
            materials_shared=", ".join(interaction.materials_shared) if interaction.materials_shared else None,
            samples_distributed=", ".join(interaction.samples_distributed) if interaction.samples_distributed else None,
            sentiment=interaction.sentiment,
            outcome=interaction.outcome,
            follow_up_actions=", ".join(interaction.follow_up_actions) if interaction.follow_up_actions else None,
            discussion_summary=interaction.discussion_summary,
        )

        db.add(new_interaction)
        db.commit()
        db.refresh(new_interaction)

        return new_interaction

    @staticmethod
    def get_all_interactions(db: Session):
        return db.query(Interaction).all()

    @staticmethod
    def get_interaction(
        db: Session,
        interaction_id: int,
    ):
        return (
            db.query(Interaction)
            .filter(Interaction.id == interaction_id)
            .first()
        )

    @staticmethod
    def update_interaction(
        db: Session,
        interaction_id: int,
        interaction: InteractionCreate,
    ):

        existing = (
            db.query(Interaction)
            .filter(Interaction.id == interaction_id)
            .first()
        )

        if not existing:
            return None

        existing.hcp_name = interaction.hcp_name
        existing.interaction_type = interaction.interaction_type
        existing.interaction_date = interaction.interaction_date
        existing.interaction_time = interaction.interaction_time
        existing.attendees = ", ".join(interaction.attendees) if interaction.attendees else None
        existing.topics_discussed = ", ".join(interaction.topics_discussed) if interaction.topics_discussed else None
        existing.materials_shared = ", ".join(interaction.materials_shared) if interaction.materials_shared else None
        existing.samples_distributed = ", ".join(interaction.samples_distributed) if interaction.samples_distributed else None
        existing.sentiment = interaction.sentiment
        existing.outcome = interaction.outcome
        existing.follow_up_actions = ", ".join(interaction.follow_up_actions) if interaction.follow_up_actions else None
        existing.discussion_summary = interaction.discussion_summary

        db.commit()
        db.refresh(existing)

        return existing