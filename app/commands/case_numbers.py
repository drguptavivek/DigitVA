"""``flask case-numbers`` commands (docs/policy/case-numbers.md, digitva-awv5d)."""
import click

from app.services import case_number_service


@click.group("case-numbers")
def case_numbers_group():
    """Case and interview numbers."""


@case_numbers_group.command("backfill")
@click.option("--apply", "apply", is_flag=True, help="Write the changes (default: a dry run that writes nothing).")
@click.option("--backup-verified", is_flag=True,
              help="Required with --apply: a database backup was taken and its restore verified.")
@click.option("--actor", default=None, help="Required with --apply: who runs it, for the audit record.")
@click.option("--batch-size", default=case_number_service.BACKFILL_BATCH, show_default=True, type=click.IntRange(1, 10000))
def backfill_command(apply: bool, backup_verified: bool, actor: str | None, batch_size: int) -> None:
    """Renumber existing cases, number existing interviews and code existing
    devices. Idempotent and resumable; prints counts only. --apply rewrites
    case ids in place, so it needs --backup-verified and --actor."""
    if apply and not backup_verified:
        raise click.UsageError("--apply rewrites case ids; take and verify a backup, then add --backup-verified.")
    if apply and not (actor or "").strip():
        raise click.UsageError("--apply needs --actor: who runs it, for the audit record.")
    counts = case_number_service.backfill(apply=apply, batch_size=batch_size, actor=actor.strip() if apply else None)
    click.echo(("applied" if apply else "dry run") + ": " + "  ".join(f"{k}={v}" for k, v in counts.items()))


def init_app(app) -> None:
    app.cli.add_command(case_numbers_group)
