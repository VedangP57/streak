// Finds and prints all perfect numbers below 10000
function findPerfectNumbers() {
    for (let num = 1; num < 10000; num++) {
        let sum = 0;
        for (let i = 1; i <= num / 2; i++) {
            if (num % i === 0) {
                sum += i;
            }
        }
        if (sum === num) {
            console.log(num);
        }
    }
}

findPerfectNumbers();
