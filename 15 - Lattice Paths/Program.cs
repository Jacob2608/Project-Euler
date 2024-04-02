using System;

namespace PE15__Lattice_Paths
{
    class Program
    {
        static void Main(string[] args)
        {
            int n = 20;
            long numPaths = 1;

            for (int i = 2*n; i > n; i--)
            {
                numPaths *= i;
                numPaths /= 2 * n + 1 - i;
            }

            Console.WriteLine(numPaths);
        }
    }
}

/* This looks like an abstarct solution.
 * It works because we can write the paths in combinations of right (R) and down (D)
 * For a combination to take you from top left to bottom right it must be of length 2n and be half Rs and half Ds
 * Therefore the number of possible ways is 2n C n.
 * This is 2n! / (n!n!)
 * The for loop here does this in a simplified way, so only the top n of 2n and one of the bottom ns are considered.
 * The for loop also interlaces the numbers to prevent numPaths exceeding the max capacity of a long. */