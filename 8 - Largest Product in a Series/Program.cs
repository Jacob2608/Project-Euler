using System;
using System.IO;
// this project took me ages to get to work: it worked for a four digit sequence but not 13. It turned out the logic was correct, but a long was needed instead of an int
namespace PE8__Largest_product_in_a_series
{
    class Program
    {
        static void Main(string[] args)
        {
            string number = File.ReadAllText("number.txt");

            //initialise segment
            int[] segment = new int[13]; //adjust length here
            segment[0] = 0;
            for (int i = 1; i < segment.Length; i++) segment[i] = Convert.ToInt32(Convert.ToString(number[i - 1]));

            //check for largest product
            long largestProduct = 0;
            for (int i = segment.Length - 1; i < number.Length; i++)
            {
                //new segment
                for (int j = 0; j < segment.Length - 1; j++) segment[j] = segment[j + 1];
                segment[segment.Length - 1] = Convert.ToInt32(Convert.ToString(number[i]));

                //calculate product
                long product = 1;
                for (int j = 0; j < segment.Length; j++) product *= segment[j];

                //replace product if larger
                if (product > largestProduct) largestProduct = product;
            }

            Console.WriteLine("Largest Product: " + largestProduct);
        }
    }
}
