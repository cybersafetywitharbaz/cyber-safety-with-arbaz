# TryHackMe Advent of Cyber 2026 - Day 23: IAM Home Alone

- User: Arbaz Ahmed Naveed (arbazchuahan)
- Room: IAM Home Alone
- Room URL: https://tryhackme.com/room/awssecurity-aoc2026-qajqc5u42z
- Advent page: https://tryhackme.com/adventofcyber26
- Date solved: 2026-12-23 (Asia/Karachi)
- Topic: Cloud / AWS IAM privilege escalation and role chaining (Easy, 30 mins). Free AWS cloud lab in us-east-1; nothing paid, no subscription taken.
- Result: Room complete - 7/7 items, 100%. Advent calendar showed Day 23 Completed, Days 1-23 complete, Day 24 still locked (unlocks 24 Dec, 4:00 PM GMT / 9:00 PM PKT).
- Verified live totals after completion: Level 54, 127 rooms completed, SOC Level 1 path 31%, Advent 23/24, 22-day streak, 14 badges.
- Provenance note: when the room was opened shortly after the 9:00 PM PKT unlock it was already In Progress (14%), Task 1 was already complete, the AWS lab was already running, and one Task 4 answer was already correct from a concurrent session. The IAM users, policies, trust relationships, bucket contents and Lambda invocation were independently verified/completed in this run; answers already correct were verified, not claimed as newly submitted.

## Tasks and questions

### Task 1: Introduction
- No question - mark as complete (already complete on arrival).
- Scenario: start as a low-privilege temporary IAM user in the provided AWS account and find a chain of misconfigurations left in the Wareville power plant account to unlock the plant. Objectives: IAM enumeration, IAM roles and `sts:AssumeRole`, role chaining / privilege escalation, and S3 + Lambda in the chain.

### Task 2: Enumeration
- Question: How many IAM users exist in the account?
- Answer: `6`
- Evidence: IAM > Users listed six users, including the current temporary user and users named `echo`, `mcskidy` and `techo`.

### Task 3: Finding A Way
- Question: What is the name of the first role you can assume?
- Answer: `PowerPlantAuditRole`
- Evidence: the temporary user's inline `TempUserPolicy` allowed broad IAM read/enumeration actions (`iam:List*` / `iam:Get*` style permissions including ListUsers, ListRoles, GetUser, GetRole and role-policy reads), CloudShell session actions, and `sts:AssumeRole` on `PowerPlantAuditRole` (and also on `PowerPlantOpsRole`). The audit role's trust policy trusted the temporary user directly with no MFA or external-ID condition. Its policy `PowerPlantAuditPolicy` allowed `s3:ListBucket` / `s3:GetObject` on the vault bucket and `sts:AssumeRole` on `PowerPlantOpsRole`.

### Task 4: Escalation
- Question 1: What is the access code?
- Answer: `TechoWasHere99`
- Question 2: What is the name of the second role you need to assume?
- Answer: `PowerPlantOpsRole`
- Evidence: after assuming `PowerPlantAuditRole`, the S3 vault bucket (`wareville-powerplant-vault-<account>`) contained `README.txt`, `flag.txt`, `ops-access.txt` and `password.txt`. The access code was in `password.txt`; the second role name was in `ops-access.txt` and was also confirmed in the IAM policies.

### Task 5: Unlock
- Question: Enter the flag returned by the Lambda function.
- Answer: `THM{th3_f1n4l_sh0wd0wn}`
- Evidence: assuming `PowerPlantOpsRole` gave access to the `PowerPlantUnlock` Lambda function. Invoking it with the access code returned status 200 and the flag.

### Task 6: Epilogue
- No question - mark as complete. Room then showed 100% / Room completed.

## Walkthrough

Opened https://tryhackme.com/adventofcyber26 signed in as arbazchuahan after the 9:00 PM PKT unlock and opened Day 23, "IAM Home Alone".

1. **Enumerate IAM.** In the AWS console: IAM > Users showed 6 users. Opening the current temporary user showed the inline `TempUserPolicy`: broad IAM enumeration permissions plus `sts:AssumeRole` on the power-plant roles. That single policy was the way in - a temporary user should never be able to enumerate the whole account and assume privileged roles.
2. **Inspect the first role.** IAM > Roles > `PowerPlantAuditRole`: its trust policy allowed the temporary user to assume it with no MFA/external-ID condition, and `PowerPlantAuditPolicy` granted read access to the S3 vault plus `sts:AssumeRole` on `PowerPlantOpsRole`. A supposedly read-only audit role that can assume an operations role is the role-chaining flaw.
3. **Assume the audit role and read S3.** Using Switch Role to `PowerPlantAuditRole`, then S3 > `wareville-powerplant-vault-<account>`: `password.txt` held the access code `TechoWasHere99`, and `ops-access.txt` named the second role, `PowerPlantOpsRole`. Plaintext secrets and role names in S3 turned read access into full escalation material.
4. **Assume the ops role and invoke Lambda.** Switching back, then Switch Role to `PowerPlantOpsRole`, then Lambda > `PowerPlantUnlock` > Test with this event:

```json
{"password": "TechoWasHere99"}
```

The function returned:

```json
{"statusCode": 200, "body": "ACCESS GRANTED - Power plant control restored!\nFlag: THM{th3_f1n4l_sh0wd0wn}"}
```

5. Submitted the flag in Task 5 and marked the Epilogue complete: 7/7, 100%, Advent 23/24.

Equivalent CLI chain (the run above used the AWS console; account ID redacted):

```bash
aws sts get-caller-identity
aws iam list-users
aws iam list-roles
aws sts assume-role --role-arn arn:aws:iam::<account>:role/PowerPlantAuditRole --role-session-name audit
# export the returned temporary credentials, then:
aws s3 ls s3://wareville-powerplant-vault-<account>/
aws s3 cp s3://wareville-powerplant-vault-<account>/password.txt -
aws s3 cp s3://wareville-powerplant-vault-<account>/ops-access.txt -
aws sts assume-role --role-arn arn:aws:iam::<account>:role/PowerPlantOpsRole --role-session-name ops
# export the returned temporary credentials, then:
aws lambda invoke --function-name PowerPlantUnlock \
  --payload '{"password":"TechoWasHere99"}' \
  --cli-binary-format raw-in-base64-out response.json
cat response.json
```

## Flags / answers
- Task 2: `6`
- Task 3: `PowerPlantAuditRole`
- Task 4 Q1: `TechoWasHere99`
- Task 4 Q2: `PowerPlantOpsRole`
- Task 5: `THM{th3_f1n4l_sh0wd0wn}`

## Lessons learned
- Least privilege: a temporary user must not hold broad `iam:List*`/`iam:Get*` enumeration plus `sts:AssumeRole` to privileged roles. Scope AssumeRole to specific roles with conditions such as MFA, ExternalId, source identity and permission boundaries.
- Role chaining amplifies one weak identity: an audit/read-only role must never be able to assume an operations role, and trust policies should not trust a single low-privilege user unconditionally.
- Never store plaintext access codes or internal role names in S3 (`password.txt`, `ops-access.txt`). Use Secrets Manager or SSM Parameter Store with tight policies, encryption, rotation and access logging; keep S3 Block Public Access, bucket policies and CloudTrail data events on.
- A Lambda "unlock" gated only by a shared static password is weak: require IAM-authenticated invocation, short-lived tokens, rate limiting and audit logging.
- Detection: alert in CloudTrail on `sts:AssumeRole` from temporary users, IAM enumeration bursts (ListUsers/ListRoles), AssumeRole chains in sequence, S3 GetObject on sensitive objects, Lambda invokes by newly assumed roles, and dormant or oddly named IAM users.
