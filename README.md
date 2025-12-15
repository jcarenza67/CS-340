## How do you write programs that are maintainable, readable, and adaptable?

I try to build things in small pieces with clear responsibility, then connect them together. In this course, the biggest example was separating database logic into the CRUD Python module (Project One) and then reusing it inside the dashboard (Project Two). That kept my dashboard code focused on UI behavior (filters, table, map, chart) while the CRUD module handled database access and queries. The advantage is that if the database connection details, authentication, or query logic needs to change later, I can update one module instead of hunting through the entire dashboard code. It also makes the code easier to test and reuse.

In the future, I could reuse the CRUD module in other dashboards, scripts, or APIs that need to talk to the same MongoDB collection. For example, I could build a small command-line tool to insert and validate new animal intake records, or build a REST API that uses the same module so different front ends can access the data consistently.

## How do you approach a problem as a computer scientist?

I start by translating requirements into concrete behaviors and data rules, then I implement and test one requirement at a time. For Grazioso Salvare’s database and dashboard requirements, that meant identifying what fields mattered for the rescue filters, confirming how the queries should work, and then building the dashboard pieces so the widgets stay in sync with the current filtered dataset. I treated it like a real client request: meet the functional requirements first (correct filtering and display), then improve usability and cleanup (readability, removing unused fields, consistent layout).

This felt different from smaller assignments in other courses because it was more end-to-end. It wasn’t just “write a function” or “answer a question.” It was connecting a database, building a usable interface, and making sure the whole thing behaved correctly as a system. In the future, I’d use the same strategy: clarify requirements, model the data first, prototype queries early, and then build the interface around verified query results. I’d also document assumptions (like required fields and expected value formats) so future changes don’t silently break filters.

## What do computer scientists do, and why does it matter?

Computer scientists build systems that turn real-world needs into reliable software solutions. In this project, the dashboard makes the database usable for decision-making instead of just storage. For a company like Grazioso Salvare, this kind of tool matters because it saves time and reduces mistakes: staff can quickly filter and review animals that match specific rescue criteria, visualize locations, and work from the same consistent dataset without manually searching through raw records.

Work like this helps a company operate faster and more accurately, and it scales better as the dataset grows. Instead of adding more manual effort as more records come in, the software supports the workflow and keeps information accessible, organized, and actionable.
