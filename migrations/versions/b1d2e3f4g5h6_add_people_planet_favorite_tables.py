"""Add People, Planet, Favorite tables and username to User

Revision ID: b1d2e3f4g5h6
Revises: a5cffa318ac2
Create Date: 2026-03-02 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b1d2e3f4g5h6'
down_revision = 'a5cffa318ac2'
branch_labels = None
depends_on = None


def upgrade():
    # Add username column to user table
    op.add_column('user', sa.Column('username', sa.String(length=80), nullable=True))
    op.create_unique_constraint('uq_user_username', 'user', ['username'])

    # Create planet table
    op.create_table(
        'planet',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=120), nullable=False),
        sa.Column('diameter', sa.String(length=40), nullable=True),
        sa.Column('rotation_period', sa.String(length=40), nullable=True),
        sa.Column('orbital_period', sa.String(length=40), nullable=True),
        sa.Column('gravity', sa.String(length=40), nullable=True),
        sa.Column('population', sa.String(length=40), nullable=True),
        sa.Column('climate', sa.String(length=80), nullable=True),
        sa.Column('terrain', sa.String(length=80), nullable=True),
        sa.Column('surface_water', sa.String(length=20), nullable=True),
        sa.PrimaryKeyConstraint('id'),
    )

    # Create people table
    op.create_table(
        'people',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=120), nullable=False),
        sa.Column('birth_year', sa.String(length=20), nullable=True),
        sa.Column('eye_color', sa.String(length=40), nullable=True),
        sa.Column('gender', sa.String(length=40), nullable=True),
        sa.Column('hair_color', sa.String(length=40), nullable=True),
        sa.Column('height', sa.String(length=20), nullable=True),
        sa.Column('mass', sa.String(length=20), nullable=True),
        sa.Column('skin_color', sa.String(length=40), nullable=True),
        sa.Column('homeworld_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['homeworld_id'], ['planet.id']),
        sa.PrimaryKeyConstraint('id'),
    )

    # Create favorite table
    op.create_table(
        'favorite',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('people_id', sa.Integer(), nullable=True),
        sa.Column('planet_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['people_id'], ['people.id']),
        sa.ForeignKeyConstraint(['planet_id'], ['planet.id']),
        sa.ForeignKeyConstraint(['user_id'], ['user.id']),
        sa.PrimaryKeyConstraint('id'),
    )


def downgrade():
    op.drop_table('favorite')
    op.drop_table('people')
    op.drop_table('planet')
    op.drop_constraint('uq_user_username', 'user', type_='unique')
    op.drop_column('user', 'username')
