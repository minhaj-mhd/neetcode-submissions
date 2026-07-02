func isAnagram(s string, t string) bool {

hmap := make( map[rune]int)
if len(s) != len(t){
    return false
}
for _,v := range s{
    hmap[v]++
}
for _,v := range t{
    hmap[v]--
    if hmap[v] < 0 {
        return false
    }
}

// for _, v := range hmap {
    
// }
return true
}
