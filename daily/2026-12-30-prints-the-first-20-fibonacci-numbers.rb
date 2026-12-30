# Prints the first 20 Fibonacci numbers.
def fibonacci(n)
  a, b = 0, 1
  n.times do
    puts a
    a, b = b, a + b
  end
end

fibonacci(20)
