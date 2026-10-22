# Check connection: what each failure means

Each row is the message a failed step shows, the usual cause, and the fix. The steps run in this order: connect, put, get,
delete, public url. The first failure is the one to read.

| Step | Message (or the start of it) | Usual cause | Fix |
|---|---|---|---|
| any | the key is invalid or revoked — update the Secret that holds it | The access key ID or secret is wrong, was revoked or expired, or the secret was changed in one place and not the other. | Create a new key at the service, update both workspace secrets, then Check connection again. |
| any | the key can't access this bucket — check which buckets the token is scoped to | The key is valid but not allowed on this bucket (a token scoped to another bucket, or read-only). | Give the key Read and Write on this bucket only, or make a new one. |
| any | the bucket doesn't exist — check the bucket name and the endpoint (account) | A typo in the bucket name, or the endpoint belongs to a different account or region. | Compare the bucket name and the endpoint with the service's dashboard. The name never changes after the bucket is added: add a new connection if it was wrong. |
| any | the endpoint can't be reached (DNS or network) — check the endpoint URL | A typo in the endpoint, the wrong region, or a network that can't reach it. | Check the endpoint address. The endpoint of a bucket can't be edited: add a new connection with the right one. |
| any | access refused — the key is invalid, revoked, or can't access this bucket | The service refused without saying which: a bad key, a revoked key, or a key with no access. | Treat it as the first two rows: check the key and its scope. |
| connect | Endpoint refused: … | The platform's endpoint policy doesn't allow this address (for example one on a private network). | A platform admin changes which endpoints workspaces may use. |
| connect | the endpoint must resolve to public addresses only | The endpoint resolves to a private address. | Use the service's public endpoint, or ask a platform admin whether private addresses are allowed. |
| put | (any error) | Writing to the bucket failed: no write permission, a full bucket, or a bucket policy. | Check that the key can write, then Check connection. |
| get | skipped: the put failed | Not a separate problem: fix the put first. | See the put row. |
| delete | (any error) | The key can write but not delete. | Allow delete for the key; Marvin removes its own test file after each check. |
| public url | the public URL answered 4xx or 5xx: is public access on for the bucket, at this address? | Public access is off, or the public address isn't the one that serves this bucket. | Turn on public access (R2.dev address or a custom domain) and copy that address, not the API address. |
| public url | the public URL served something else: does it point at this bucket (and prefix)? | The public address belongs to another bucket, or a custom domain is pointed at the wrong place. | Point the public address at this bucket, with the same prefix. |
| public url | the public URL couldn't be fetched: … | The address doesn't resolve or answers with an error. | Check the address and that the domain is live; try it in a browser. |

## Not in the table

Say that the message isn't one you know, quote it, and suggest the next thing to check: the endpoint, the bucket name, the
key's scope, then the public address. Don't guess a cause the message doesn't support.
