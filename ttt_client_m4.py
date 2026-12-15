# Simple Networked Tic-Tac-Toe Client - Milestone 4
# The client uses HTTP to read game state and submit moves to the server.

import requests

SERVER_URL = "http://127.0.0.1:5000"


def display_board(board):
    print()
    print(f" {board[0]:1} | {board[1]:1} | {board[2]:1} ")
    print("---+---+---")
    print(f" {board[3]:1} | {board[4]:1} | {board[5]:1} ")
    print("---+---+---")
    print(f" {board[6]:1} | {board[7]:1} | {board[8]:1} ")
    print()


def get_game_state():
    try:
        response = requests.get(SERVER_URL + "/game/state", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("The server did not respond in time.")
    except requests.exceptions.ConnectionError:
        print("Could not connect to the server.")
    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error.response.status_code)
    except requests.exceptions.JSONDecodeError:
        print("The server returned invalid JSON.")
    return None


def send_move(position):
    try:
        response = requests.post(
            SERVER_URL + "/game/move", json={"position": position}, timeout=5
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("The server did not respond in time.")
    except requests.exceptions.ConnectionError:
        print("Could not connect to the server.")
    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error.response.status_code)
        try:
            print("Server message:", error.response.json()["error"])
        except (ValueError, KeyError, TypeError):
            pass
    except requests.exceptions.JSONDecodeError:
        print("The server returned invalid JSON.")
    return None


def reset_game():
    try:
        response = requests.post(SERVER_URL + "/game/reset", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("The server did not respond in time.")
    except requests.exceptions.ConnectionError:
        print("Could not connect to the server.")
    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error.response.status_code)
        try:
            print("Server message:", error.response.json()["error"])
        except (ValueError, KeyError, TypeError):
            pass
    except requests.exceptions.JSONDecodeError:
        print("The server returned invalid JSON.")
    return None


def main():
    print("TIC-TAC-TOE")
    print()
    print("Board positions:")
    print("0 | 1 | 2")
    print("--+---+--")
    print("3 | 4 | 5")
    print("--+---+--")
    print("6 | 7 | 8")

    while True:
        game_state = get_game_state()
        if game_state is None:
            print("Unable to retrieve the game state. Ending the client.")
            break

        board = game_state["board"]
        current_player = game_state["current_player"]
        status = game_state["status"]
        display_board(board)

        if status == "won":
            print("Player " + current_player + " wins!")
        elif status == "draw":
            print("The game is a draw!")

        if status != "playing":
            choice = input("Enter R to reset the game or Q to quit: ").strip().lower()
            if choice == "q":
                break
            if choice != "r":
                print("Please enter R or Q.")
                continue
            if reset_game() is None:
                print("Unable to reset the game.")
                break
            continue

        position = input(
            "Player " + current_player + ", enter a position (0-8), R to reset, or Q to quit: "
        ).strip().lower()
        if position == "q":
            break
        if position == "r":
            if reset_game() is None:
                print("Unable to reset the game.")
                break
            continue
        if not position.isdigit():
            print("Please enter a number.")
            continue
        position = int(position)
        if position < 0 or position > 8:
            print("Please enter a position from 0 to 8.")
            continue
        if board[position] != "":
            print("That position is already occupied.")
            continue
        if send_move(position) is None:
            # Next loop will attempt to retrieve the latest state.
            continue


if __name__ == "__main__":
    main()
