class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        let small, big
        let prevMap = {} // val to index

        for (let i =0; i < nums.length ; i++) {
            let diff = target - nums[i]
            if (diff in prevMap) {
                return [i, prevMap[diff]]
            }

            prevMap[nums[i]] = i
        }   
    }
}
