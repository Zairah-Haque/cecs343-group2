Decision: Not to work futher on account creations or creating a user profile.

Because: Due to the complexity anfd lack of time we decided to drop the issue. Its not a need. 

Rejected: 
- Building a unique user profile because we don't have the time to create one.
- Building a guest profile/demo profile because we also don't have time but would be resource intensive as there would be an additional database.
   
Cost: We would need a separate database and unti/route testing to store unique user ids, which would lead to the application (app.py) to be overloaded and need an additional database dedicated to user creation.



```mermaid
flowchart TD
    A["Choose whether to add account features"] --> B["Build full account creation and profile"]
    A --> C["Build a limited profile"]
    A --> D["Do not add accounts or profiles"]
    B --> E["Rejected: too complex for the available time"]
    C --> F["Rejected: still adds unnecessary data handling"]
    D --> G["Accepted: not needed for current requirements"]
```
