// A simple vending machine simulation as a state machine in Go.

package main

import (
	"fmt"
)

// State represents the current state of the vending machine.
type State int

const (
	Idle State = iota
	WaitingForCoin
	DispensingItem
)

// VendingMachine represents the vending machine.
type VendingMachine struct {
	state State
}

// InsertCoin transitions the vending machine to the WaitingForCoin state.
func (vm *VendingMachine) InsertCoin() {
	if vm.state == Idle {
		vm.state = WaitingForCoin
		fmt.Println("Coin inserted. Please select an item.")
	} else {
		fmt.Println("Please insert a coin first.")
	}
}

// SelectItem transitions the vending machine to the DispensingItem state.
func (vm *VendingMachine) SelectItem() {
	if vm.state == WaitingForCoin {
		vm.state = DispensingItem
		fmt.Println("Item dispensed. Thank you!")
	} else {
		fmt.Println("Please insert a coin first.")
	}
}

// VendingMachine represents the vending machine.
func main() {
	vm := &VendingMachine{state: Idle}
	vm.InsertCoin()
	vm.SelectItem()
}
