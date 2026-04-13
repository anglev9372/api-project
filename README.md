I chose the OpenFoodFacts API. This api does not require an API key to run. It provides nutrition and ingredient
information about foods. 

This program calls the OpenFoodFacts API to obtain the sugar and energy content of a food that the user inputs.
Sugar content is returned in grams, and energy content is returned in kcal. If possible, the program will return
the amount of sugar and energy in one serving of the product. However, if the serving size is not given by the 
API, then the program will attempt to find this information per 100 g of the food item. There is error handling in
case the API does not have the required information. If a product has no nutriment information in the API, then the 
program will automatically search the next product. The API may also not have either the energy or sugar information.
If the facts that are present are lacking or unsatisfactory, then the user can choose to search the next product 
returned by the api. The program does not stop running until the user types no. 

When using the program, try to give a prompt that is not too specific nor too general. For instance, if you wanted to
find the nutrition facts for strawberries, this is how these prompts would work:

strawberry (too vague, would return anything strawberry flavored)

Driscoll's organic summer strawberries (too specific, unlikely that this exact product is in the API)

fresh strawberries (specific enough about the type of product but also general)

Branded products work better the more popular the brand is. However, this can result in undesired products getting returned.
When this happens, use the "Search next product" feature by typing "yes" or anything but "no" when prompted by the program.

Example search: typing "coca cola" returns the information for Cappy PULPY. Type "yes" when prompted until a satisfactory product is returned.

Also, for a product that has several different variants, make sure to specify which one while staying general.

Example search: typing "coke" returns the information for Coke Zero. Make sure to specify "coca cola classic" to get results for the right product.

