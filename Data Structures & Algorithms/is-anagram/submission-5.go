func isAnagram(s string, t string) bool {
s_len := len(s)
t_len := len(t)

if s_len != t_len{
	return false
}

s_tracker := make(map[rune]int)
t_tracker := make(map[rune]int)

for i := range s{
	k := rune(s[i])
	j := rune(t[i])
	s_tracker[k]++
	t_tracker[j]++
}
fmt.Println(s_tracker,t_tracker)
for i := range s {
	k := rune(s[i])

	if s_tracker[k] != t_tracker[k]{
		return false
	}
}
return true
}
