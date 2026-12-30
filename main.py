import pandas as pd

# Step 1: Create customer ticket data

def generate_tickets():

    names = [
        "Rahul", "Priya", "Amit", "Sneha", "Rohan",
        "Neha", "Arjun", "Pooja", "Karan", "Anjali"
    ]

    categories = [
        "Technical", "Payment", "Account",
        "Network", "Software"
    ]

    urgency_levels = ["High", "Medium", "Low"]

    descriptions = [
        "Unable to log in",
        "Payment not completed",
        "Account password issue",
        "Internet connection problem",
        "Application not working"
    ]

    tickets = []

    for i in range(50):

        ticket = {
            "Ticket_ID": f"T{i+1:03d}",
            "Customer_Name": names[i % len(names)],
            "Category": categories[i % len(categories)],
            "Urgency": urgency_levels[i % len(urgency_levels)],
            "Description": descriptions[i % len(descriptions)]
        }

        tickets.append(ticket)

    return tickets


# Step 2: Create DataFrame

def create_dataframe(tickets):

    df = pd.DataFrame(tickets)

    return df


# Step 3: Save tickets in CSV

def save_tickets(df):

    df.to_csv("support_tickets.csv", index=False)

    print("Support tickets CSV created successfully!")


# Step 4: Analyse tickets by category

def category_analysis(df):

    summary = df["Category"].value_counts()

    print("\nCategory-wise Summary:")
    print(summary)

    summary.to_csv("category_summary.csv")


# Step 5: Analyse tickets by urgency

def urgency_analysis(df):

    summary = df["Urgency"].value_counts()

    print("\nUrgency-wise Summary:")
    print(summary)

    summary.to_csv("urgency_summary.csv")


# Step 6: Combined category and urgency analysis

def combined_analysis(df):

    summary = df.groupby(
        ["Category", "Urgency"]
    ).size().reset_index(name="Total_Tickets")

    print("\nCombined Summary:")
    print(summary)

    summary.to_csv(
        "category_urgency_summary.csv",
        index=False
    )


# Step 7: Main function

def main():

    tickets = generate_tickets()

    df = create_dataframe(tickets)

    save_tickets(df)

    category_analysis(df)

    urgency_analysis(df)

    combined_analysis(df)

    print("\nTotal Tickets:", len(df))


if __name__ == "__main__":
    main()