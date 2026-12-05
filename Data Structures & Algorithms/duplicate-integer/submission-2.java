class Solution {
    public boolean hasDuplicate(int[] nums) {
        Set<Integer> searched = new HashSet();

        for(int n: nums){
            if(searched.contains(n)){
                return true;
            }else{
                searched.add(n);
            }
        }
        return false;
    }
}