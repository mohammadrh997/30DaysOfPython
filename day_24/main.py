import numpy as np

# Generate 30 student exam scores
# mean = 70 (average score), sigma = 10 (spread), 30 students
scores = np.random.normal(70, 10, 30)
print('Scores:', scores)

# Round to whole numbers and clip between 0-100
scores = np.clip(scores.astype(int), 0, 100)

print('Scores:', scores)
print()
print('Highest score:', np.max(scores))
print('Lowest score:', np.min(scores))
print('Class average:', round(np.mean(scores), 1))
print('Median:', np.median(scores))
print('Std deviation:', round(np.std(scores), 1))
print()

# How many students passed (score >= 50)
passed = scores[scores >= 50]
failed = scores[scores < 50]
print(f'Passed: {len(passed)} students')
print(f'Failed: {len(failed)} students')

# Grade distribution
print()
print('A (90-100):', len(scores[(scores >= 90)]))
print('B (80-89):', len(scores[(scores >= 80) & (scores < 90)]))
print('C (70-79):', len(scores[(scores >= 70) & (scores < 80)]))
print('D (60-69):', len(scores[(scores >= 60) & (scores < 70)]))
print('F (0-59):', len(scores[scores < 60]))