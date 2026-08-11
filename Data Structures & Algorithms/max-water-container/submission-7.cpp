auto init = [](){
    ios_base ::sync_with_stdio(false);
    cin.tie(NULL);
    return 0;}();



class Solution {
public:
    int maxArea(vector<int>& heights) {
        int max_area =0;
        int p1 = 0;
        int p2 = heights.size()-1;
        while(p2 >p1){
            int height = min(heights[p1],heights[p2]);
            int width = p2-p1;
            int  current_area = height*width;
            if (current_area >max_area){
                max_area =current_area;
            }
            if (heights[p1]>heights[p2]){
                p2-=1;
            }
            else{
                p1+=1;
            }
    }
        return max_area;
}};
