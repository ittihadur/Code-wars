
# 8kyu - Collinearity
#
# Problem:
# Write a function collinearity(x1, y1, x2, y2) that returns a Boolean
# indicating whether two vectors are collinear.
#
# Both vectors start at the origin (0, 0).
#
# Collinear vectors lie on the same straight line, regardless of
# whether they point in the same or opposite directions.
#
# Constraints:
# - All coordinates are integers.
# - -1000 <= any coordinate <= 1000
#
# Important considerations:
# - Handle cases where any coordinate is zero.
# - Avoid division-by-zero errors.
# - A vector with coordinates (0, 0) is collinear with every vector.
#
# Examples:
# (1, 1, 1, 1)   -> True
# (1, 2, 2, 4)   -> True
# (1, 1, 6, 1)   -> False
# (1, 2, -1, -2) -> True
# (1, 2, 1, -2)  -> False
# (4, 0, 11, 0)  -> True
# (0, 1, 6, 0)  -> False
# (4, 4, 0, 4)   -> False
# (0, 0, 0, 0)   -> True
# (0, 0, 1, 0)   -> True
# (5, 7, 0, 0)   -> True
#
# Solution:

def collinearity(x1, y1, x2, y2):
    first_outcome = x1 * y2
    second_outcome = x2 * y1
    
    if first_outcome == second_outcome:
        return True
    else:
        return False