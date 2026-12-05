class Solution {
    public int[] twoSum(int[] nums, int target) {

        HashMap<Integer, Integer> map = new HashMap();

        for(int i=0; i <nums.length; i++){
            map.put(nums[i], i);
        }

        int[] results = new int[2];
        for(int i=0; i <nums.length; i++){
            int v = target - nums[i];
            if(map.containsKey(v) && i != map.get(v)){
                results[0] = i;
                results[1] = map.get(v);
                break;
            }
        }

        Arrays.sort(results);
        return results;
    }
}
