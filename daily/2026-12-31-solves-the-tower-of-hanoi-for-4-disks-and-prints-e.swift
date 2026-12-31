// Solves the Tower of Hanoi for 4 disks and prints each move
func hanoi(_ n: Int, _ from: String, _ to: String, _ aux: String) {
    if n == 1 {
        print("Move disk 1 from \(from) to \(to)")
        return
    }
    hanoi(n - 1, from, aux, to)
    print("Move disk \(n) from \(from) to \(to)")
    hanoi(n - 1, aux, to, from)
}

hanoi(4, "A", "C", "B")
