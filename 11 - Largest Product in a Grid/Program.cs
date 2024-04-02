using System;
using System.IO;

namespace PE11__Largest_Product_in_a_Grid
{
    class Program
    {
        static void Main(string[] args)
        {
            /*
             * reading the numbers from the file and converting them into a 2D array
             * numbers[x,y]
             * numbers[0,0] is top-left
             * numbers[19,19] is bottom-right
             * numbers[1,0] is top row, second from left etc
             */
            string fileData = File.ReadAllText("numbers.txt");
            int[,] numbers = new int[20, 20];

            int n = 0;
            int i = 0;
            string segment = "";
            while (n < 400)
            {
                if(fileData[i] != ' ' && fileData[i] != '\n')
                {
                    segment += fileData[i];
                }
                else
                {
                    numbers[n % 20, (n - n % 20) / 20] = Convert.ToInt32(segment); 
                    segment = "";
                    n++;
                }
                i++;
            }

            //finding largest product
            int largestProduct = 0;
            int product;
            for (int x = 0; x <= 19; x++)
            {
                for (int y = 0; y <= 19; y++)
                {
                    //checking horizontally
                    if (x <= 16)
                    {
                        product = numbers[x, y] * numbers[x + 1, y] * numbers[x + 2, y] * numbers[x + 3, y];
                        if (product > largestProduct) largestProduct = product;
                    }
                    //checking vertically
                    if (y <= 16)
                    {
                        product = numbers[x, y] * numbers[x, y + 1] * numbers[x, y + 2] * numbers[x, y + 3];
                        if (product > largestProduct) largestProduct = product;
                    }
                    //checking diagonally down (top-left to bottom-right)
                    if (x <= 16 && y <= 16)
                    {
                        product = numbers[x, y] * numbers[x + 1, y + 1] * numbers[x + 2, y + 2] * numbers[x + 3, y + 3];
                        if (product > largestProduct) largestProduct = product;
                    }
                    //checking diagonally up (bottom-right to top-left)
                    if (x <= 16 && y >= 3)
                    {
                        product = numbers[x, y] * numbers[x + 1, y - 1] * numbers[x + 2, y - 2] * numbers[x + 3, y - 3];
                        if (product > largestProduct) largestProduct = product;
                    } 
                }
            }

            Console.WriteLine(largestProduct);
        }
    }
}
