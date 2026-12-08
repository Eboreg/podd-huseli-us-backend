from django import forms
from django.core.management import call_command
from django.tasks import task
from django_ox.registry import ArgsForm, schedulable
from spodcat.models import Podcast


class PruneTasksArgs(ArgsForm):
    older_than = forms.CharField(required=False)
    include_failed = forms.BooleanField(required=False)


@schedulable("prune-tasks", form=PruneTasksArgs)
@task
def prune_tasks(older_than: str = "7d", include_failed: bool = False):
    args = ["--older-than", older_than]
    if include_failed:
        args.append("--include-failed")
    call_command("ox_prune", *args)


class GetAudioRequestLogsArgs(ArgsForm):
    environment = forms.CharField(required=False)
    complete = forms.BooleanField(required=False)
    no_bots = forms.BooleanField(required=False)
    podcasts = forms.ModelMultipleChoiceField(queryset=Podcast.objects, required=False)


@schedulable("get-audio-request-logs")
@task
def get_audio_request_logs(
    environment: str | None = None,
    complete: bool = False,
    no_bots: bool = False,
    podcasts: list[str] | None = None,
):
    import ipdb
    ipdb.set_trace()
    args = []
    if environment:
        args += ["--environment", environment]
    if complete:
        args.append("--complete")
    if no_bots:
        args.append("--no-bots")
    if podcasts:
        args.extend(podcasts)
    call_command("get_audio_request_logs", *args)


@schedulable("purge-challenges")
@task
def purge_challenges():
    call_command("purge_challenges")


@schedulable("get-missing-audio-file-data")
@task
def get_missing_audio_file_data():
    call_command("get_missing_audio_file_data")
