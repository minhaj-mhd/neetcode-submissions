func topKFrequent(nums []int, k int) []int {
hmap := make(map[int]int)
for _,v := range nums{
    hmap[v] ++
}
array := make([][2]int , 0 , len(hmap))

for num,count := range hmap{
    array = append(array,[2]int{count,num})
}

fmt.Println(array)
sort.Slice(array, func(i,j int) bool{
    return array[i][0] > array[j][0]
})
fmt.Println(array)
res := make([]int, k)
for i:=0 ; i<k; i++{
    res[i] = array[i][1]
}
return res
}
