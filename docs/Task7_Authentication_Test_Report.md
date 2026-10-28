\*\*AUTH-03 – Logout and Access Control\*\*



\- \*\*Action:\*\* Logged in to the test account and clicked Logout.

\- \*\*Observed result:\*\* The Account menu displayed Login after logout. Accessing `http://localhost:3000/#/administration` returned `403 – You are not allowed to access this page!`.

\- \*\*Conclusion:\*\* Access to the Administration page was blocked after logout. This supports the expected access-control behavior, but does not independently prove that the previous session token was invalidated.

\- \*\*Status:\*\* Partially tested; session invalidation requires further verification.

\- \*\*Evidence:\*\* `evidence/task7\_auth03\_logout\_access\_denied.png`

