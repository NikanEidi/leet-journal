heights = [1,8,6,2,5,4,8,3,7]
p_left = 0
p_right = len(heights) - 1
hw = 0

while p_left < p_right:
    #! wbw = water between wall
    #! dbw = distance between wall
    dbw = p_right - p_left
    sh = min(heights[p_left], heights[p_right])
    wbw = dbw * sh
    if hw < wbw:
        hw = wbw
    if heights[p_left] <heights[p_right]:
        p_left += 1
    elif heights[p_left] > heights[p_right]:
        p_right -= 1
    else:
        p_left += 1
        p_right -= 1

print(hw)