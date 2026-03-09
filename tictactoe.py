def horizontal_winner(game_board=[]):
	for row in game_board:
		if row.count(row[0]) == len(row) and row[0] != 0:
			print(f"<!> Horizontal Winner", row[0])
			return True
def vertical_winner(game_board=[]):
	num_rows = len(game_board)
	num_cols = len(game_board[0])
	column_values = []
	for c in range(num_cols):
		column_values = []
		for r in range(num_rows):
			column_values.append(game_board[r][c])
			if column_values.count(column_values[0]) == num_cols and column_values[0] != 0:
				print(f"<!> Vertical Winner", column_values[0])
				return True
def diagonial_winner(game_board=[]):
	diagonial_values = []
	for i in range(len(game_board)):
		diagonial_values.append(game_board[i][i])
		if diagonial_values.count(diagonial_values[0]) == len(game_board) and diagonial_values[0] != 0:
			print(f"<!> Diagonial winner", diagonial_values[0])
			return True
def is_winner(game_board=[]):
	winner = False
	winner = (horizontal_winner(game_board) == True
			or vertical_winner(game_board) == True
			or diagonial_winner(game_board) == True)
	return winner

def game_board(game_map=[], player=0, row_choice=0, column_choice=0, onlyDisplay=True):
	try:
		if not onlyDisplay:
			if game_map[row_choice][column_choice] == 0:
				game_map[row_choice][column_choice] = player
			else:
				print('<!> To pole jest juz zajete')

		# display game board
		print("\t0 1 2")
		for count, row in enumerate(game_map):
			print(count, end='\t')
			for r in row:
				print (str(r), end=' ')
			print('')
			#print (count, row)
		return game_map
	except Exception as e:
		print("wyjatek", e)
		return game_map

play = True
players = ['x', 'y']
while play:
		print ("Nowa gra:")
		game = [[0,0,0],
				[0,0,0],
				[0,0,0]]
		game = game_board(game)

		game_won = False
		current_player = 0
		while not game_won:
			print ("> Gracz: ", players[current_player])
			column_choice = input("Wybierz kolumne: ")
			row_choice = input("Wybierz wiersz: ")
			game = game_board(game, players[current_player], int(row_choice), int(column_choice), False)
			game_won = is_winner(game)
			print("won?", game_won)
			current_player = int(not current_player)


