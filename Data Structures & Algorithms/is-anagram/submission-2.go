func isAnagram(s string, t string) bool {
s_len := len(s)
t_len := len(t)

if s_len != t_len{
	return false
}

s_tracker := make(map[string]int)
t_tracker := make(map[string]int)

for i := range(s_len){
	k := string(s[i])
	j := string(t[i])
	value , exists := s_tracker[k]
	if exists{
		fmt.Println("exists")
		s_tracker[k]= value + 1
	}else{
		s_tracker[k] = 1
	}
	value , exists = t_tracker[j]
	if exists{
		fmt.Println("exists")
		t_tracker[j]= value + 1
	}else{
		t_tracker[j] = 1
	}
}
fmt.Println(s_tracker,t_tracker)
for i := range(s_len){
	k := string(s[i])

	if s_tracker[k] != t_tracker[k]{
		return false
	}
}
return true
}
