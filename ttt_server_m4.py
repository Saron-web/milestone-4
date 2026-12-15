# Simple Networked Tic-Tac-Toe Server - Milestone 4
# The server stores the board and validates every move it receives.
from flask import Flask, jsonify, request

app = Flask(__name__)

# Board positions are numbered 0 through 8. Empty positions contain "".
board = [""] * 9
current_player = "X"
status = "playing"


def check_winner(player):
    winning_lines = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    )
    return any(all(board[i] == player for i in line) for line in winning_lines)


@app.route('/game/state', methods=['GET'])
def get_state():
    return jsonify({'board': board, 'current_player': current_player, 'status': status})


@app.route('/game/move', methods=['POST'])
def make_move():
    global current_player, status
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({'error': 'Invalid JSON'}), 400
    if 'position' not in data:
        return jsonify({'error': 'Missing position'}), 400
    position = data['position']
    if type(position) is not int:
        return jsonify({'error': 'Position must be an integer'}), 400
    if position < 0 or position > 8:
        return jsonify({'error': 'Invalid position'}), 400
    if status != 'playing':
        return jsonify({'error': 'Game has already finished'}), 409
    if board[position] != '':
        return jsonify({'error': 'Position occupied'}), 409

    board[position] = current_player
    if check_winner(current_player):
        status = 'won'
    elif '' not in board:
        status = 'draw'
    else:
        status = 'playing'
        current_player = 'O' if current_player == 'X' else 'X'
    return jsonify({'board': board, 'current_player': current_player, 'status': status})


@app.route('/game/reset', methods=['POST'])
def reset_game():
    global board, current_player, status
    board = [''] * 9
    current_player = 'X'
    status = 'playing'
    return jsonify({'board': board, 'current_player': current_player, 'status': status})


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
