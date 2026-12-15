"""The va_research_projects copy of a va_project_master row.

va_forms.project_id still points at va_research_projects, so each project
that has forms keeps a row there. va_project_master is the source of truth
(admin edits it); this module is the one place that copies it across.
"""
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import insert

_legacy = sa.table(
    "va_research_projects",
    sa.column("project_id"),
    sa.column("project_code"),
    sa.column("project_name"),
    sa.column("project_nickname"),
    sa.column("project_status"),
    sa.column("project_registered_at"),
    sa.column("project_updated_at"),
)


def sync_legacy_project(connection, project, *, create: bool = False) -> None:
    """Copy code, name, nickname and status from *project* (a VaProjectMaster).

    Updates the existing row; with ``create=True`` inserts it when missing
    (first form sync). Takes a Connection so the flush hook can use it.
    """
    values = {
        "project_code": project.project_code,
        "project_name": project.project_name,
        "project_nickname": project.project_nickname,
        "project_status": project.project_status.name,
        "project_updated_at": sa.func.now(),
    }
    if create:
        stmt = insert(_legacy).values(
            project_id=project.project_id, project_registered_at=sa.func.now(), **values
        ).on_conflict_do_update(index_elements=["project_id"], set_=values)
    else:
        stmt = _legacy.update().where(_legacy.c.project_id == project.project_id).values(**values)
    connection.execute(stmt)
