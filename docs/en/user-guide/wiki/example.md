# Walkthrough Example { #_1 }

Import a registration notice for the Weekend Book Club, ask about the deadline in a project conversation, then open the citation to verify the answer.

## Prepare the registration notice

For this walkthrough, use an administrator account. [Configure a knowledge maintenance model](configure-models-and-parsing.md) and [create a project](../projects-and-sessions.md) called `Weekend Book Club` in the current workspace.

Save the following text as `Book Club Registration.md`.

```markdown
# Book Club Registration

The Weekend Book Club meets twice a month. Each session has 20 places.
Look for a confirmation email after you register.

## How to register

1. Choose a session from this month’s reading list.
2. Enter your nickname and email address and submit the form.
3. Show the registration code from the confirmation email at check-in.

## Time and place

- Saturdays from 2 pm to 4 pm
- Second-floor reading area at Qinghe Bookstore
- Registration closes at 6 pm on the day before the event.

## Cancellations and the waitlist

To cancel, use the link in your confirmation email.
We offer open places to people in waitlist order.
```

## Create the knowledge base and import the file

1. Open **Wiki → New Wiki**, enter `Book Club Wiki` and click **Create knowledge library**.
2. Open the new knowledge base and select **Resources**. Click the folder icon with a plus sign next to **Folders**, enter `Event Schedule` and click **Create folder**.
3. Click **Import source** at the top right. Check that **Destination folder** is **Event Schedule**, upload `Book Club Registration.md` and click **Start import**.

## Check the generated page

1. Open **Overview → Processing & to-dos → All tasks** and click the file name. When **Parsing details** shows **Completed**, check that the **Save pages** row says **Searchable**.
2. Under **Generated knowledge pages**, open the page about registration. Click the notice under **Sources** and check the deadline.

If the status is **Parsed**, follow the steps in [Processing Status](tasks-and-troubleshooting.md) to generate knowledge pages.

## Ask a question in the project

1. Return to **Overview**. Click **Manage** next to **Linked projects**, then click **Link project**.
2. Select **Weekend Book Club** and click **Link project**. Check that the project shows **Automatic retrieval enabled**.
3. Start a conversation in **Weekend Book Club** and send `@wiki When does book club registration close? Please cite the source.`
4. Check that the answer says **6 pm on the day before the event**. Open the citation and verify it against **Time and place** in `Book Club Registration.md`.

To share the knowledge base, grant other members at least read access in [Members & Permissions](members-and-management.md). If the answer lacks supporting evidence, use the [Wiki FAQ](../../help/wiki-faq.md) to check the project link, retrieval settings and document status.
