import numpy as np
score = np.array([85, 90, 78, 92, 88])
score_mean = np.mean(score)
score[score < 80] = 0
print ("Mean Score:", score_mean)
print ("Updated Scores:", score)
print ("Scores greater than mean:", score[score > score_mean])