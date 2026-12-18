// Runtime: 0 ms (Top 100.00%) | Memory: 56.00 MB (Top 29.85%)

var removeElement = function(nums, val) {
    for(let i = 0; i < nums.length; i++){
        if(nums[i] === val){
            nums.splice(i, 1);
            i--;
        }
    }
    return nums.length;
};
