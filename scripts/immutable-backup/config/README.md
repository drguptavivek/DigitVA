# AWS configuration template

[`aws-settings.example.json`](aws-settings.example.json) records the settings
used for the Mumbai-to-Hyderabad deployment. The three placeholders are
filled from the operator's private deployment record. This file groups the
inputs for several AWS APIs. Apply each configuration to its own resource.
The schedule starts disabled during setup. Enable it after the manual runs
and monthly-copy verification in the runbook pass.

Render a local copy outside the checkout from the repository root:

```sh
: "${AWS_ACCOUNT_ID:?set the DigitVA AWS account ID}"
: "${SOURCE_BUCKET:?set the Mumbai source bucket}"
: "${DESTINATION_BUCKET:?set the Hyderabad backup bucket}"
umask 077
rendered=$(mktemp)
jq --arg account "$AWS_ACCOUNT_ID" --arg source "$SOURCE_BUCKET" \
  --arg destination "$DESTINATION_BUCKET" \
  'walk(if type == "string" then
       gsub("__AWS_ACCOUNT_ID__"; $account)
       | gsub("__SOURCE_BUCKET__"; $source)
       | gsub("__DESTINATION_BUCKET__"; $destination)
     else . end)' \
  scripts/immutable-backup/config/aws-settings.example.json > "$rendered"
```

Keep the rendered file private. Confirm that `aws sts get-caller-identity`
using the intended operator profile returns the expected account before
applying settings. Supply that profile and the explicit region for AWS CLI
operations. For example, inspect the proposed policies with
`jq '.s3.destination.BucketPolicy, .iam' "$rendered"`.

| Section | Apply or compare with |
| --- | --- |
| `s3.destination` | Create the Hyderabad bucket with Object Lock support. Apply ownership, public access, encryption and TLS settings to that bucket. Set the recorded Compliance default after the isolated pilot restore. |
| `s3.sourceReplication` | Compare by rule ID with the Mumbai bucket's current replication configuration before applying. S3 uses one replication role per configuration. Preserve unrelated rules and account for their permissions in that role. |
| `s3.sourceLifecycleAddition` | Merge the legacy v2 rule by ID into Mumbai's current lifecycle configuration. Preserve other rules and the bucket's existing transition size setting. |
| `iam` | Apply each trust policy and matching inline access policy to its own role. Attach `AmazonSSMManagedInstanceCore` to the legacy role so the existing SSM management path keeps working. |
| `lambda` and `eventbridge` | Use the Lambda code and environment configuration from the parent directory. Set concurrency and log retention separately. Add the invoke permission for the exact rule ARN and attach the target. Require successful manual runs before enabling the scheduled rule. |
| `cloudwatchAlarms` and `snsTopicPolicy` | Use each alarm configuration independently. Confirm the subscription through the recipient's inbox and verify the confirmed count in SNS. |

The deployment order, restore procedures and read-back checks are in the
[immutable backup runbook](../../../docs/current-state/immutable-backup-recovery.md).
