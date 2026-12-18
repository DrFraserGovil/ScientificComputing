// Add up the first hundred million terms of 1/1 + 1/2 + 1/3 + ...
#include <iostream>

int main()
{
    int n = 100000000;
    double total = 0.0;
    for (int i = 1; i <= n; i++)
    {
        total += 1.0 / i;
    }
    std::cout << "Sum from 1/1 to 1/" << n << " = " << total << std::endl;
    return 0;
}
