# Global Access Ecosystem

Canonical path: `backend/access/global_ecosystem/global_access_ecosystem/`

This is the central RBAC authorization boundary. It uses default-deny, least-privilege, explicit role-to-resource/action policies, and active user-to-role assignments. Supreme Owner Admin receives global full control (`resources=[*], actions=[*]`). Owner Admin, Admin, Super Admin, Manager, Moderator, Editor, Contributor, Support, Viewer, and Guest receive their own bounded access policies.

Role display names do not grant permissions. Custom role permissions are separate from the role label and cannot exceed the creator's own permissions. No user receives access merely because a profile ID is reserved; an active assignment is required.
