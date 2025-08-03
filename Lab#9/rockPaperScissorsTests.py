#Zach Brower
#Lab 9
#Test rockPaperScissors game with asserts





from rockPaperScissors import generateComputerMove
def test_generateComputerMove():
    assert generateComputerMove(1) == 1
    assert generateComputerMove(2) == 2
    assert generateComputerMove(3) == 3



from rockPaperScissors import playRound
def test_playRound():
    assert playRound(1, 1) == "Draw"
    assert playRound(1, 3) == "Player win"
    assert playRound(1, 2) == "Computer win"
    assert playRound(2, 1) == "Player win"
    assert playRound(3, 1) == "Computer win"


from rockPaperScissors import determineWinner
def test_determineWinner():
    assert determineWinner(2, 0) == "Player wins"
    assert determineWinner(0, 2) == "Computer wins"
    assert determineWinner(0, 1) == None