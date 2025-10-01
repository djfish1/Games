package main

import "fmt"

func main() {
    players := [2]rune{'X', 'O'}
    var taken [3][3]rune
    fmt.Println("Hello, welcome to Tic-Tac-Toe!")
    initBoard(&taken)
    haveWinner := false
    var winner rune
    iMove := -1
    for !haveWinner {
        iMove++
        player := players[iMove % 2]
        var x, y = promptForMove(player, taken)
        fmt.Printf("You chose (%d, %d)\n", x, y)
        taken[x][y] = player
        printBoard(taken)
        winner = getWinner(taken)
        if winner == 'X' || winner == 'O' {
            haveWinner = true
        }
    }
    if haveWinner {
        fmt.Println(string(winner), "wins!")
    } else {
        fmt.Println("It's a draw!")
    }
}

func promptForMove(player rune, taken [3][3]rune) (int, int) {
    fmt.Printf("It's %s's turn.\n", string(player))
    var xPos, yPos int
    for true {
        fmt.Print("Enter your coordinates as a pair of integers (<right> <down> from 0 to 2): ")
        fmt.Scan(&xPos, &yPos)
        if taken[xPos][yPos] != ' ' {
            fmt.Println("That spot is already taken by", string(taken[xPos][yPos]))
        } else {
            break
        }
    }
    return xPos, yPos
}

func printBoard(taken [3][3]rune) {
    fmt.Println("_____")
    for iy := 0; iy < 3; iy++ {
        fmt.Print("|")
        for ix := 0; ix < 3; ix++ {
            fmt.Print(string(taken[ix][iy]))
        }
        fmt.Println("|")
    }
    fmt.Println("_____")
}

func initBoard(taken* [3][3]rune) {
    for iy := 0; iy < 3; iy++ {
        for ix := 0; ix < 3; ix++ {
            taken[ix][iy] = ' '
        }
    }
}

func getWinner(taken [3][3]rune) (rune) {
    // Check rows
    for iy := 0; iy < 3; iy++ {
        var first rune = taken[0][iy]
        allSame := true
        for ix := 1; ix < 3 && allSame; ix++ {
            if taken[ix][iy] != first {
                allSame = false
            }
        }
        if allSame {
            return first
        }
    }
    // Check columns
    for ix := 0; ix < 3; ix++ {
        var first rune = taken[ix][0]
        allSame := true
        for iy := 1; iy < 3 && allSame; iy++ {
            if taken[ix][iy] != first {
                allSame = false
            }
        }
        if allSame {
            return first
        }
    }
    // Check the diagonals
    if (taken[0][0] == taken[1][1] && taken[0][0] == taken[2][2]) ||
        (taken[0][2] == taken[1][1] && taken[1][1] == taken[2][0]) {
        return taken[1][1]
    }
    return ' '
}
