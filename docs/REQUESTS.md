# Project requests

«ابدأ مشروعك» saves each request to Firestore, and `/admin/` lists them: status, internal notes, WhatsApp and call buttons, search, delete. New requests appear without reloading. It fits the free Firebase plan.

It is active on the Firebase project `jonixtech-744ca`. With the two values of step 5 empty, the form would hand the summary to WhatsApp or email instead.

## Setup, once

Keep this order: the account must exist before the rules are published.

1. In console.firebase.google.com create a project (Analytics is not needed).
2. Authentication: Get started, Email/Password, Enable.
3. Authentication, Users, Add user: `admin@jonix.tech` with a strong password. The rules let this address alone see the requests. In Settings, User actions, turn off "Enable create (sign-up)".
4. Firestore Database: Create database, production mode. In Rules, paste `firestore.rules` from this repository and publish.
5. Project settings, Your apps, Web: register an app and copy `projectId` and `apiKey` into `firebase` in `src/config.ts`. Both are public by design.
6. Authentication, Settings, Authorized domains: add the site's domain.

## Limits

- Nothing alerts you when the dashboard is closed.
- The form is public, so someone could send junk. The rules check the shape and size of a request, not how many are sent. Firebase App Check is the next step if that happens.
- Requests hold names and phone numbers. Delete the ones no longer needed.

## Testing locally

`firebase emulators:start --project demo-jonix`, then build with `PUBLIC_FIREBASE_PROJECT=demo-jonix PUBLIC_FIREBASE_KEY=demo PUBLIC_FIREBASE_EMULATOR=1`.
