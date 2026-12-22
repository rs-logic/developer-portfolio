// CppProject01.cpp : This file contains the 'main' function. Program execution begins and ends there.

#include <iostream>
#include "bitcoin.h"

int main()
{
    double price = getBitcoinPrice();
    if (price < 0) {
        std::cerr << "Failed to retrieve Bitcoin price." << std::endl;
        return 1;
    }
    else {
        std::cout << "Bitcoin price: $" << price << std::endl;
        return 0;
    }
}


