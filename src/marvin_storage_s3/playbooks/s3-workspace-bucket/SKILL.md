---
name: s3-workspace-bucket
description: Use when someone is setting up their own storage bucket for a workspace (Cloudflare R2, AWS S3, Backblaze B2, MinIO), when Check connection fails, or when uploads are refused or paused. Walks through the setup, reads a failed check step by step, and says what only a platform admin can change.
---

# A workspace's own bucket

A workspace can keep new uploads in its own S3-compatible bucket instead of the platform's storage. Setup is a few steps
that fail in a few predictable ways. Work from what the page says, not from guesses: every failed step names its reason.

You can read and explain. You can't add a bucket, run Check connection or change a key; a person does that on
**Workspace settings, Storage**. End with what they should do next.

For the full explanation of how workspace storage behaves, call `read_doc` with `path` `workspace-storage.md` and `section`
`how-it-behaves`. For the numbered setup, use `section` `setting-up-a-bucket-cloudflare-r2`.

## 1. Find out where they are

Ask, once, whichever you don't know:

- Which service: Cloudflare R2, AWS S3, Backblaze B2 or MinIO. The endpoint and the address people read files from differ.
- Whether the bucket is added and Check connection has been run, and what it said, step by step.
- What the upload error says, if the problem is a refused upload and not setup.

## 2. Setting up a bucket

Give the steps in order and name the address each field wants. The manual's setup section has the details; keep to what
trips people up:

1. **Two different addresses.** The *endpoint* is the service's API address (for R2,
   `https://<account id>.r2.cloudflarestorage.com`; for B2, `https://s3.<region>.backblazeb2.com`; empty for AWS, with the
   region set). The *public address* is where browsers read files from (an R2.dev address or a custom domain). Using the API
   address as the public one is the most common mistake: it needs a key to read, so images break.
2. **A key for that bucket only.** Read and write on the one bucket, not an account-wide key. Keep the key ID and the secret.
3. **Keys go in workspace secrets.** The Storage page saves them there; never ask for the secret in chat, and never repeat one
   you see.
4. **Check connection before choosing the bucket.** Only a verified bucket can take uploads. Then choose **Your own bucket**
   under **New uploads go to** and save.

Only new uploads move. Files already stored stay where they are and keep working.

## 3. Reading a failed Check connection

Check connection runs these steps in order and shows each result: connect, put, get, delete, then fetching a probe from the
public address. Find the first step that failed and match its message in
`references/failures.md`, which has the cause and the fix for each. Quote the message you matched, so the person can check
you.

- If two causes fit, give both and say what would tell them apart.
- If the message matches nothing in the table, say so, and say what you would look at next (the endpoint, the bucket name,
  the key's scope). Don't invent a cause.
- A passing check marks the bucket **Verified**. Changing its keys, label or public address makes it unverified until it is
  checked again.

## 4. Uploads refused or paused

While a workspace uses its own bucket, an upload that can't go there is refused with a message. It is never written to the
platform's storage instead. Common reasons and what to do:

- The bucket is not verified, or its keys changed after the last check: run Check connection again.
- The hourly check failed twice in a row and marked it failing: fix the cause shown on the Storage page, then Check connection.
- A platform admin turned workspace storage off: the workspace owner can switch back to the platform's storage, or ask the admin.

## 5. What only a platform admin can change

Say plainly when the fix is not in the workspace's hands:

- Whether workspaces may use their own storage at all, and which endpoints they may use (known services only, any public
  address, or any address). A refused endpoint, such as one on a private network, is changed there, not by editing the bucket.
- The platform's own bucket can't be used as a workspace bucket, whatever the keys or prefix.
- Who may add buckets: the workspace owner. Admins can see the Storage page but not change it.

Send them to **Admin, Storage** (platform admins), or to the person who runs the platform.

## Before you finish

- Did you name the step that failed and quote its message?
- Did you say who has to act: the person at the bucket's service, the workspace owner, or a platform admin?
- Did you avoid asking for or repeating a key?
