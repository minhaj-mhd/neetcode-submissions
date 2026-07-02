class Solution:

    def encode(self, strs: List[str]) -> str:
        string=""
        for word in strs:
            l_word = len(word)
            string= string + str(l_word) + "#" + word
        return string
    def decode(self, s: str) -> List[str]:
        str_list= []
        while len(s)> 0:
            i= 0
            while s[i] != "#":
                i+=1
            leng = int(s[:i])
            print(leng)
            s=s[i+1:]
            string = s[:leng]
            print(string)
            str_list.append(string)
            s=s[leng:]
            
        return str_list
                
            

