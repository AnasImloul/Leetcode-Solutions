// Runtime: 59 ms (Top 5.83%) | Memory: 63.10 MB (Top 5.67%)

var removeDuplicates = function(nums) {
    for (i = 0; i < nums.length; i++) {
        //Next number is identical to current one
        if (nums[i] == nums[i+1]) {
            nums.splice(i, 1);
            i--;
        }
    }
};
