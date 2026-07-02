class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count = 0 
        l = list(filter(lambda x:int(x[11:13]) > 60,details))
        return len(l)