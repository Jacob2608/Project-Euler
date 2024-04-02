using System;

namespace PE6__Sum_square_difference
{
    class Program
    {
        static void Main(string[] args)
        {
            //sum of the squares
            int sumOfSquares = 0;
            for (int i = 1; i <= 100; i++)
            {
                sumOfSquares += i * i;
            }

            //square of the sum
            int sum = 0;
            for (int i = 1; i <= 100; i++)
            {
                sum += i;
            }
            int squareOfSum = sum * sum;

            Console.WriteLine(squareOfSum - sumOfSquares);
        }
    }
}
