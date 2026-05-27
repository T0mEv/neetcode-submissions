class Solution {
    public int maxProfit(int[] prices) {

        if (prices == null || prices.length == 0){
            return 0;
        }

        int lowestPriceSeenSoFar = prices[0];
        int currentHighestProfit = 0;
        int proposedProfit = 0;

        for (int i = 1; i < prices.length; i++){

            proposedProfit = prices[i] - lowestPriceSeenSoFar;
            if (proposedProfit > currentHighestProfit){
                currentHighestProfit = proposedProfit;
            }
            if (prices[i] < lowestPriceSeenSoFar){
                lowestPriceSeenSoFar = prices[i];
            }
        }
        return currentHighestProfit;
    }
}
