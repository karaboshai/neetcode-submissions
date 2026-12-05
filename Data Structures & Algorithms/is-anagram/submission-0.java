class Solution {
    public boolean isAnagram(String s, String t) {
        String[] Sstr = s.split("");
        String[] Tstr = t.split("");

        Arrays.sort(Sstr);
        Arrays.sort(Tstr);

        if(Arrays.equals(Sstr, Tstr)){
            return true;
        }
        return false;
    }
}
