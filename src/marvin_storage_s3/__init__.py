"""S3-compatible storage for Marvin: Cloudflare R2, AWS S3, MinIO, Backblaze B2.

One plugin, slug ``s3``, with both sides of the storage contract:

- the asset provider (``STORAGE_PROVIDER=s3``): uploads live in a bucket, served from its public
  custom domain or through presigned URLs;
- the backup target (a ``backup.targets[]`` entry of type ``s3``): database dumps, the config archive
  and the asset mirror go to a bucket, in the same layout Marvin's old off-site job wrote.

It also gives every workspace one system Playbook (``playbooks/s3-workspace-bucket``, SDK 0.16): how to set up a workspace's own
bucket and read a failed Check connection. It is read from this package, so it updates with the plugin.
"""

from marvin_integration_sdk import playbook_blueprint
from marvin_integration_sdk.storage import StoragePlugin

from .provider import S3StorageProvider
from .target import S3BackupTarget

__all__ = ["S3BackupTarget", "S3StorageProvider", "plugin"]


def plugin() -> StoragePlugin:
    """The ``marvin.storage_providers`` entry point."""
    return StoragePlugin(
        slug="s3",
        name="S3-compatible (R2, AWS S3, MinIO, B2)",
        provider=S3StorageProvider,
        target=S3BackupTarget,
        description="Asset storage and backups in an S3-compatible bucket: Cloudflare R2, AWS S3, MinIO, Backblaze B2.",
        playbooks=(playbook_blueprint(__package__, "playbooks/s3-workspace-bucket", scope="system"),),
    )
