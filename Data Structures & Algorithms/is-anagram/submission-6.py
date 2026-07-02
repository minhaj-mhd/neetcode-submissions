class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        track_s = {}
        track_t = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            if s[i] in track_s.keys():
                track_s[s[i]] += 1
            else:
                track_s[s[i]] = 1
            if t[i] in track_t.keys():
                track_t[t[i]] += 1
            else:
                track_t[t[i]] = 1
        if len((track_s.keys() & track_t.keys())) != len(track_s.keys()):
            return False

        for i in range(len(s)):
            if track_s[s[i]] != track_t[s[i]]:
                return False
        return True

        