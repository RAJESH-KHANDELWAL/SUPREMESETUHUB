# Backend User Identification CI Ecosystem

Validates the canonical user-identification implementation in `backend/users` and its global compatibility exports in `backend/user/global_ecosystem/global_user_ecosystem`.

The permanent User ID is generated centrally as `USR-` plus 16 uppercase hexadecimal characters. Profile, page, company, team, project, role, and session identifiers remain separate entity identifiers linked to the User ID; they must not replace or multiply a person's permanent User ID.

Python CI runs the focused pytest suite. PHP provides syntax/structural checks and launches the same canonical Python suite so both entry points validate the same implementation.
