import os
import time

# making team / individual events with team size variable and team amount variable

players = {"Dan Johnson", "Claire Trainer"}
events = {
    "200M Sprint": {
        "eventtype": "individual",
        "datatype": "time",
    },
    "100M Sprint": {
        "eventtype": "individual",
        "datatype": "time",
    },
    "Football": {
        "eventtype": "team",
        "datatype": "score",
        "teamamount": 2,
    }
}

all_scores = {}


def Menu():
    os.system('cls')
    print("1. Leaderboard")
    print("2. Edit Players")
    print("3. Start Tournament")
    selection = input("Enter Selection: ")
    if selection == "1":
        Leaderboard()
    elif selection == "2":
        EditPlayers()
    elif selection == "3":
        if len(players) > 1:
            StartTournament()
        else:
            os.system('cls')
            print("Not enough players! Please add players on the main menu.")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            Menu()

def Leaderboard():
    os.system('cls')

    if "all_scores" not in globals() or not all_scores:
        print("No scores recorded yet!")
        print("This message will disappear in 5 seconds.")
        time.sleep(5)
        Menu()
        return

    events_list = list(all_scores.keys())
    print("Events List:")
    for i, event in enumerate(events_list, 1):
        print(f"{i}. {event}")

    print(" ")
    while True:
        user_input = input("Enter the event to view leaderboard: ")
        os.system('cls')

        try:
            event_index = int(user_input)
        except ValueError:
            print("Invalid input! Please enter a number.")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            os.system('cls')
            continue

        if event_index < 1 or event_index > len(events_list):
            print("Invalid event number!")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            os.system('cls')
            continue

        selected_event = events_list[event_index - 1]
        break

    event_scores = all_scores[selected_event]

    sorted_scores = sorted(event_scores.items(), key=lambda x: x[1])

    print(f"=== Leaderboard for {selected_event} ===")
    for i, (player, score) in enumerate(sorted_scores, 1):
        print(f"{i}. {player}: {score:.2f}s")

    print(" ")
    back = input("ENTER to go back")
    Menu()

def EditPlayers():
    os.system('cls')
    print("1. Add Player")
    print("2. Remove Player")
    print("3. Back")
    selection = input("Enter Selection: ")
    if selection == "1":
        os.system('cls')
        print("Adding player...")
        print(" ")
        name = input("Enter Player Name: ")
        if name in players:
            os.system('cls')
            print("Player already exists! Please use a different name.")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            EditPlayers()
        else:
            players.add(name)
            os.system('cls')
            print("Player", name, "has been added!")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            EditPlayers()
    elif selection == "2":
        os.system('cls')
        print("Removing player...")
        print(" ")
        for i, player in enumerate(players, 1):
            print(f"{i}. {player}")
        player = int(input("Enter Player To Remove: "))
        if 1 <= player <= len(players):
            player_to_remove = list(players)[player - 1]
            players.remove(player_to_remove)
            os.system('cls')
            print("Player", player_to_remove, "has been removed!")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            EditPlayers()
        else:
            print("Player does not exist! Please use a number from the list.")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            EditPlayers()
    elif selection == "3":
            Menu()

def StartTournament():
    os.system('cls')
    global all_scores

    # ---------- EVENT SELECTION ----------
    while True:
        events_list = list(events)

        for i, event in enumerate(events_list, 1):
            print(f"{i}. {event}")

        user_input = input("Enter Event To Start: ")
        os.system('cls')

        try:
            event_index = int(user_input)
        except ValueError:
            print("Invalid input detected! Please enter numbers only.")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            os.system('cls')
            continue

        if event_index < 1 or event_index > len(events_list):
            print(f"Invalid event selection: {event_index}")
            print("This message will disappear in 5 seconds.")
            time.sleep(5)
            os.system('cls')
            continue

        event_name = events_list[event_index - 1]
        current_event = events[event_name]
        break

    if current_event.get("eventtype") == "team":
        # ---------- TEAM CREATION ----------
        teams = {}

        for i in range(current_event.get("teamamount")):
            team_name = input(f"Enter Team {i + 1} Name: ")
            teams[team_name] = {
                "players": set(),
                "score": 0,
                "scorers": []
            }
            os.system('cls')

        # ---------- PLAYER ASSIGNMENT ----------
        available_players = list(players)

        for team_name in teams:
            while True:
                print(f"Select players for team: {team_name}\n")

                for i, player in enumerate(available_players, 1):
                    print(f"{i}. {player}")

                user_input = input(
                    f"\nEnter players for {team_name} (1,2,3 etc): "
                )
                os.system('cls')

                try:
                    selected_indexes = {int(p.strip()) for p in user_input.split(",")}
                except ValueError:
                    print("Invalid input detected! Numbers only.")
                    print("This message will disappear in 5 seconds.")
                    time.sleep(5)
                    os.system('cls')
                    continue

                invalid_indexes = {
                    i for i in selected_indexes
                    if i < 1 or i > len(available_players)
                }

                if invalid_indexes:
                    invalid_str = ", ".join(map(str, sorted(invalid_indexes)))
                    print(f"Invalid player selection(s): {invalid_str}")
                    print("This message will disappear in 5 seconds.")
                    time.sleep(5)
                    os.system('cls')
                    continue

                selected_players = {
                    available_players[i - 1] for i in selected_indexes
                }

                teams[team_name]["players"] = selected_players
                available_players = [
                    p for p in available_players if p not in selected_players
                ]
                break

        # ---------- MATCH SCORING ----------
        print(f"Event Started: {current_event}\n")

        while True:
            os.system('cls')

            print("Current Score:\n")
            for team_name, team_data in teams.items():
                print(f"{team_name}: {team_data['score']}")

            print("\n1. Add score")
            print("2. Finish match")

            choice = input("\nChoose an option: ")

            if choice == "2":
                break

            if choice != "1":
                continue

            # Select team that scored
            os.system('cls')
            team_names = list(teams.keys())

            for i, team in enumerate(team_names, 1):
                print(f"{i}. {team}")

            try:
                team_choice = int(input("\nWhich team scored? ")) - 1
                scoring_team = team_names[team_choice]
            except (ValueError, IndexError):
                continue

            # Select player who scored
            os.system('cls')
            players_list = list(teams[scoring_team]["players"])

            for i, player in enumerate(players_list, 1):
                print(f"{i}. {player}")

            try:
                player_choice = int(input("\nWho scored? ")) - 1
                scorer = players_list[player_choice]
            except (ValueError, IndexError):
                continue

            # Record score
            teams[scoring_team]["score"] += 1
            teams[scoring_team]["scorers"].append(scorer)

        # ---------- RESULTS ----------
        os.system('cls')
        print("Final Score:\n")

        sorted_teams = sorted(
            teams.items(), key=lambda x: x[1]["score"], reverse=True
        )

        team_line = " vs ".join(team[0] for team in sorted_teams)
        score_line = " - ".join(str(team[1]["score"]) for team in sorted_teams)

        print(team_line)
        print(f"Score: {score_line}\n")

        for team_name, team_data in sorted_teams:
            print(f"{team_name} scorers:")
            if team_data["scorers"]:
                for scorer in team_data["scorers"]:
                    print(f"  - {scorer}")
            else:
                print("  No goals scored")
            print()

        back = input("ENTER to go back")

        if "all_scores" not in globals():
            all_scores = {}

        all_scores[event_name] = {
            team: {
                "score": data["score"],
                "scorers": data["scorers"]
            }
            for team, data in teams.items()
        }

        Menu()

            
    elif current_event.get("eventtype") == "individual":
        # ---------- PLAYER SELECTION ----------
        while True:
            players_list = list(players)

            for i, player in enumerate(players_list, 1):
                print(f"{i}. {player}")

            user_input = input("Enter Players To Add (1,2,3 etc): ")
            os.system('cls')

            try:
                selected_indexes = {int(p.strip()) for p in user_input.split(",")}
            except ValueError:
                print("Invalid input detected! Please enter numbers only.")
                print("This message will disappear in 5 seconds.")
                time.sleep(5)
                os.system('cls')
                continue

            invalid_indexes = {
                i for i in selected_indexes
                if i < 1 or i > len(players_list)
            }

            if invalid_indexes:
                invalid_str = ", ".join(str(i) for i in sorted(invalid_indexes))
                print(f"Invalid player selection(s): {invalid_str}")
                print("This message will disappear in 5 seconds.")
                time.sleep(5)
                os.system('cls')
                continue

            active_players = {players_list[i - 1] for i in selected_indexes}
            break

        print(f"Event Started: {current_event}")
        print("Event Players:", active_players)
        print(" ")

        player_scores = {}

        for player in active_players:
            os.system('cls')
            while True:
                score_input = input(f"Enter time for {player}: ")
                try:
                    score = float(score_input)
                    break
                except ValueError:
                    print("Invalid score! Please enter a number.")
                    print("This message will disappear in 5 seconds.")
                    time.sleep(5)
                    os.system('cls')

            player_scores[player] = score

        os.system('cls')

        print("Scores for this event:")
        sorted_scores = sorted(player_scores.items(), key=lambda x: x[1])

        for i, (player, score) in enumerate(sorted_scores, 1):
            print(f"{i}. {player}: {score}s")

        print("")
        back = input("ENTER to go back")

        if "all_scores" not in globals():
            all_scores = {}

        all_scores[event_name] = player_scores.copy()
        Menu()
    else:
        print("Unknown event type")

Menu()