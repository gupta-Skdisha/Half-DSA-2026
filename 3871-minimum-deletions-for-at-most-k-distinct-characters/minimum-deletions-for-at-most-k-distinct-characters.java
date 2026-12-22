class Solution {
    public int minDeletion(String s, int k) {
        HashMap<Character,Integer> map = new HashMap<>();

        for(char ch : s.toCharArray()){
            map.put(ch,map.getOrDefault(ch,0)+1);
        }

        int distinct = map.size();
        if(distinct <= 0){
            return 0;
        }
        

        ArrayList<Integer> freq= new ArrayList<>(map.values());

        Collections.sort(freq);

        int remove=distinct - k;
        int ans =0;


        for(int i =0;i<remove;i++){
            ans +=freq.get(i);
        } 
        return ans;
    }
}