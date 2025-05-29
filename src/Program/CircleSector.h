#ifndef CIRCLESECTOR_H
#define CIRCLESECTOR_H

struct CircleSector
{
	int start;
	int end;

	static int positive_mod(int i)
	{
		return (i % 65536 + 65536) % 65536;
	}

	void initialize(int point)
	{
		start = point;
		end = point;
	}

	bool isEnclosed(int point)
	{
		return (positive_mod(point - start) <= positive_mod(end - start));
	}

	static bool overlap(const CircleSector & sector1, const CircleSector & sector2)
	{
		return ((positive_mod(sector2.start - sector1.start) <= positive_mod(sector1.end - sector1.start))
			|| (positive_mod(sector1.start - sector2.start) <= positive_mod(sector2.end - sector2.start)));
	}

	void extend(int point)
	{
		if (!isEnclosed(point))
		{
			if (positive_mod(point - end) <= positive_mod(start - point))
				end = point;
			else
				start = point;
		}
	}
};

#endif
