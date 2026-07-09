"""   Problem: Container With Most Water
Problem Statement

You are given an integer array height of length n.

There are n vertical lines drawn such that the two endpoints of the i-th line are:

(i, 0)
(i, height[i])

Choose any two lines that, together with the x-axis, form a container capable of holding water.

Return the maximum amount of water the container can store.

Note: You may not slant the container.    """




def max_water(height):

    maximum = 0

    for i in range(len(height)):

        for j in range(i + 1, len(height)):

            width = j - i

            current_height = min(height[i], height[j])

            area = width * current_height

            if area > maximum:
                maximum = area

    return maximum


height = [1,8,6,2,5,4,8,3,7]

print(max_water(height))