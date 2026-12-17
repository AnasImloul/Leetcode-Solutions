<h3 align="left"> 3872. Longest Arithmetic Sequence After Changing At Most One Element</h3>
<div><p>You are given an integer array <code>nums</code>.</p>

<p>A <span data-keyword="subarray">subarray</span> is <strong>arithmetic</strong> if the difference between consecutive elements in the subarray is constant.</p>

<p>You can replace <strong>at most one</strong> element in <code>nums</code> with any <strong>integer</strong>. Then, you select an arithmetic subarray from <code>nums</code>.</p>

<p>Return an integer denoting the <strong>maximum</strong> length of the arithmetic subarray you can select.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [9,7,5,10,1]</span></p>

<p><strong>Output:</strong> <span class="example-io">5</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Replace <code>nums[3] = 10</code> with 3. The array becomes <code>[9, 7, 5, 3, 1]</code>.</li>
	<li>Select the subarray <code>[<u><strong>9, 7, 5, 3, 1</strong></u>]</code>, which is arithmetic because consecutive elements have a common difference of -2.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [1,2,6,7]</span></p>

<p><strong>Output:</strong> <span class="example-io">3</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Replace <code>nums[0] = 1</code> with -2. The array becomes <code>[-2, 2, 6, 7]</code>.</li>
	<li>Select the subarray <code>[<u><strong>-2, 2, 6</strong></u>, 7]</code>, which is arithmetic because consecutive elements have a common difference of 4.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>4 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>1 &lt;= nums[i] &lt;= 10<sup>5</sup></code></li>
</ul>
</div>
