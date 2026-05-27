class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        if (strs == null || strs.length == 0) {
            return new ArrayList<>();
        }

        Map<String, List<String>> map = new HashMap<>();

        for (String s: strs){
            char[] ch = s.toCharArray();
            Arrays.sort(ch);

            String keyVal = String.valueOf(ch);

            if (!map.containsKey(keyVal)){
                map.put(keyVal, new ArrayList<>());
            }

            map.get(keyVal).add(s);
        }

        return new ArrayList<>(map.values());
    }
}