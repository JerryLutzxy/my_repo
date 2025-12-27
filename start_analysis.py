from utils import gaze_analyzer

#注视(fix)的参数：
# maxdist	-	注视范围阈值maximal inter sample distance in pixels (default = 25)
# mindur	-	注视持续时间阈值minimal duration of a fixation in milliseconds; detected
# 			fixation cadidates will be disregarded if they are below
# 			this duration (default = 100)
#眼跳(sac)的参数：
# minlen	-	最短距离minimal length of saccades in milliseconds; all detected
# 			saccades with len(sac) < minlen will be ignored
# 			(default = 5)
# maxvel	-	最大速度velocity threshold in pixels/second (default = 40)
# maxacc	-	最大加速度acceleration threshold in pixels / second**2
# 			(default = 340)
fixlist, saclist = gaze_analyzer.analyzer("data\eye_tracking.csv", maxdist=100, mindur=2,  minlen=1, maxvel=500, maxacc=340)
print(fixlist)
print(saclist)
