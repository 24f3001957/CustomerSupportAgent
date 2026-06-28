def human_approval(state):

    if state["requires_approval"]:

        print("\n========== HUMAN APPROVAL ==========")
        print(state["response"])

        choice = input("\nApprove response? (yes/no): ").strip().lower()

        state["approved"] = (choice == "yes")

    else:
        state["approved"] = True

    return state