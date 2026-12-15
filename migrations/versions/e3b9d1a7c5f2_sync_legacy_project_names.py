"""copy va_project_master names into va_research_projects

va_research_projects took a copy of each project at first form sync and was
never updated, so renamed projects show their old name in the coding and
reviewer menus. From now on legacy_project_service keeps it in step; this
brings existing rows up to date once. Only rows that differ are touched.

Downgrade does nothing: the old names were stale copies, not data.

Revision ID: e3b9d1a7c5f2
Revises: d7a4c2e9f1b8
Create Date: 2026-12-15
"""

from alembic import op

revision = "e3b9d1a7c5f2"
down_revision = "d7a4c2e9f1b8"
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        UPDATE va_research_projects rp
        SET project_code = pm.project_code,
            project_name = pm.project_name,
            project_nickname = pm.project_nickname,
            project_status = pm.project_status,
            project_updated_at = now()
        FROM va_project_master pm
        WHERE pm.project_id = rp.project_id
          AND (rp.project_code, rp.project_name, rp.project_nickname, rp.project_status)
              IS DISTINCT FROM
              (pm.project_code, pm.project_name, pm.project_nickname, pm.project_status)
        """
    )


def downgrade():
    pass
