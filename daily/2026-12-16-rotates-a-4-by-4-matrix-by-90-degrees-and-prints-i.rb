# Rotates a 4x4 matrix by 90 degrees clockwise and prints it.
matrix = [
  [1, 2, 3, 4],
  [5, 6, 7, 8],
  [9, 10, 11, 12],
  [13, 14, 15, 16]
]

rotated = matrix.transpose.map(&:reverse)

rotated.each do |row|
  puts row.join(' ')
end
