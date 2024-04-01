#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#include "phylib.h"

/*PART I*/

// allocating memory for new still ball and assigning respective values
phylib_object *phylib_new_still_ball(unsigned char number, phylib_coord *pos)
{
	phylib_object *stillBall = (phylib_object *)malloc(sizeof(phylib_object));
	if (stillBall == NULL)
	{
		return stillBall;
	}
	stillBall->type = PHYLIB_STILL_BALL;
	stillBall->obj.still_ball.number = number;
	stillBall->obj.still_ball.pos.x = pos->x;
	stillBall->obj.still_ball.pos.y = pos->y;
	return stillBall;
}

// allocating memory for new rolling ball and assigning respective values
phylib_object *phylib_new_rolling_ball(unsigned char number, phylib_coord *pos, phylib_coord *vel, phylib_coord *acc)
{
	phylib_object *rollingBall = (phylib_object *)malloc(sizeof(phylib_object));
	if (rollingBall == NULL)
	{
		return rollingBall;
	}
	rollingBall->type = PHYLIB_ROLLING_BALL;
	rollingBall->obj.rolling_ball.number = number;
	rollingBall->obj.rolling_ball.pos.x = pos->x;
	rollingBall->obj.rolling_ball.pos.y = pos->y;
	rollingBall->obj.rolling_ball.vel.x = vel->x;
	rollingBall->obj.rolling_ball.vel.y = vel->y;
	rollingBall->obj.rolling_ball.acc.x = acc->x;
	rollingBall->obj.rolling_ball.acc.y = acc->y;
	return rollingBall;
}

// allocating memory for new hole and assigning respective values
phylib_object *phylib_new_hole(phylib_coord *pos)
{
	phylib_object *newHole = (phylib_object *)malloc(sizeof(phylib_object));
	if (newHole == NULL)
	{
		return newHole;
	}
	newHole->type = PHYLIB_HOLE;
	newHole->obj.hole.pos.x = pos->x;
	newHole->obj.hole.pos.y = pos->y;
	return newHole;
}

// allocating memory for new horizontal cushion and assigning respective values
phylib_object *phylib_new_hcushion(double y)
{
	phylib_object *hCushion = (phylib_object *)malloc(sizeof(phylib_object));
	if (hCushion == NULL)
	{
		return hCushion;
	}
	hCushion->type = PHYLIB_HCUSHION;
	hCushion->obj.hcushion.y = y;
	return hCushion;
}

// allocating memory for new vertical cushion and assigning respective values
phylib_object *phylib_new_vcushion(double x)
{
	phylib_object *vCushion = (phylib_object *)malloc(sizeof(phylib_object));
	if (vCushion == NULL)
	{
		return vCushion;
	}
	vCushion->type = PHYLIB_VCUSHION;
	vCushion->obj.vcushion.x = x;
	return vCushion;
}

// allocating memory for new table and assigning respective values
phylib_table *phylib_new_table(void)
{

	phylib_table *newTable = (phylib_table *)malloc(sizeof(phylib_table));
	if (newTable == NULL)
	{
		return newTable;
	}

	phylib_coord cornerHole1 = {0.0, 0.0};
	phylib_coord middleHole1 = {0.0, (PHYLIB_TABLE_LENGTH / 2.0)};
	phylib_coord cornerHole2 = {0.0, PHYLIB_TABLE_LENGTH};
	phylib_coord cornerHole3 = {PHYLIB_TABLE_WIDTH, 0.0};
	phylib_coord middleHole2 = {PHYLIB_TABLE_WIDTH, (PHYLIB_TABLE_LENGTH / 2.0)};
	phylib_coord cornerHole4 = {PHYLIB_TABLE_WIDTH, PHYLIB_TABLE_LENGTH};

	newTable->time = 0.0;
	newTable->object[0] = phylib_new_hcushion(0.0);
	newTable->object[1] = phylib_new_hcushion(PHYLIB_TABLE_LENGTH);
	newTable->object[2] = phylib_new_vcushion(0.0);
	newTable->object[3] = phylib_new_vcushion(PHYLIB_TABLE_WIDTH);
	newTable->object[4] = phylib_new_hole(&cornerHole1);
	newTable->object[5] = phylib_new_hole(&middleHole1);
	newTable->object[6] = phylib_new_hole(&cornerHole2);
	newTable->object[7] = phylib_new_hole(&cornerHole3);
	newTable->object[8] = phylib_new_hole(&middleHole2);
	newTable->object[9] = phylib_new_hole(&cornerHole4);
	for (int i = 10; i < PHYLIB_MAX_OBJECTS; i++)
	{
		newTable->object[i] = NULL;
	}
	return newTable;
}

/*PART II*/

// copying content from source object to destination object
void phylib_copy_object(phylib_object **dest, phylib_object **src)
{
	if (*src == NULL)
	{
		*dest = NULL;
		return;
	}
	*dest = (phylib_object *)malloc(sizeof(phylib_object));
	if (*dest == NULL)
	{
		return;
	}
	memcpy(*dest, *src, sizeof(phylib_object));
	return;
}

// copying content from table to new table copy
phylib_table *phylib_copy_table(phylib_table *table)
{
	phylib_table *tableCopy = (phylib_table *)malloc(sizeof(phylib_table));
	if (tableCopy == NULL)
	{
		return NULL;
	}

	tableCopy->time = table->time;

	for (int z = 0; z < PHYLIB_MAX_OBJECTS; z++)
	{
		tableCopy->object[z] = NULL;
	}

	for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++)
	{
		if (table->object[i] != NULL)
		{
			phylib_copy_object(&tableCopy->object[i], &table->object[i]);
			if (tableCopy->object[i] == NULL)
			{

				for (int j = 0; j < i; j++)
				{
					free(tableCopy->object[j]);
				}
				free(tableCopy);
				return NULL;
			}
		}
	}

	return tableCopy;
}

// adding object to table
void phylib_add_object(phylib_table *table, phylib_object *object)
{
	for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++)
	{
		if (table->object[i] == NULL)
		{
			table->object[i] = object;
			return;
		}
	}
	return;
}

// freeing table
void phylib_free_table(phylib_table *table)
{
	for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++)
	{
		if (table->object[i] != NULL)
		{
			free(table->object[i]);
		}
	}
	free(table);
}

phylib_coord phylib_sub(phylib_coord c1, phylib_coord c2)
{
	phylib_coord sub_result;
	sub_result.x = c1.x - c2.x;
	sub_result.y = c1.y - c2.y;
	return sub_result;
}

double phylib_length(phylib_coord c)
{
	double length = sqrt((c.x * c.x) + (c.y * c.y));
	return length;
}

double phylib_dot_product(phylib_coord a, phylib_coord b)
{
	double dot_product = ((a.x * b.x) + (a.y * b.y));
	return dot_product;
}

double phylib_distance(phylib_object *obj1, phylib_object *obj2)
{
	double xDistance = 0.0;
	double yDistance = 0.0;
	double distance = 0.0;
	if (obj1 == NULL || obj2 == NULL)
	{

		return -1.0;
	}

	if (obj1->type == PHYLIB_ROLLING_BALL)
	{

		if (obj2->type == PHYLIB_ROLLING_BALL)
		{
			xDistance = obj1->obj.rolling_ball.pos.x - obj2->obj.rolling_ball.pos.x;
			yDistance = obj1->obj.rolling_ball.pos.y - obj2->obj.rolling_ball.pos.y;
			distance = sqrt(xDistance * xDistance + yDistance * yDistance) - PHYLIB_BALL_DIAMETER;
			return distance;
		}
		else if (obj2->type == PHYLIB_STILL_BALL)
		{
			xDistance = obj1->obj.rolling_ball.pos.x - obj2->obj.still_ball.pos.x;
			yDistance = obj1->obj.rolling_ball.pos.y - obj2->obj.still_ball.pos.y;
			distance = sqrt(xDistance * xDistance + yDistance * yDistance) - PHYLIB_BALL_DIAMETER;
			return distance;
		}
		else if (obj2->type == PHYLIB_HOLE)
		{
			xDistance = obj1->obj.rolling_ball.pos.x - obj2->obj.hole.pos.x;
			yDistance = obj1->obj.rolling_ball.pos.y - obj2->obj.hole.pos.y;
			distance = sqrt(xDistance * xDistance + yDistance * yDistance) - PHYLIB_HOLE_RADIUS;
			return distance;
		}
		else if (obj2->type == PHYLIB_HCUSHION)
		{
			distance = fabs(obj1->obj.rolling_ball.pos.y - obj2->obj.hcushion.y) - PHYLIB_BALL_RADIUS;
			return distance;
		}
		else if (obj2->type == PHYLIB_VCUSHION)
		{
			distance = fabs(obj1->obj.rolling_ball.pos.x - obj2->obj.vcushion.x) - PHYLIB_BALL_RADIUS;
			return distance;
		}
	}
	return -1.0;
}

/*PART III*/

// simulating the balls rolling
void phylib_roll(phylib_object *new, phylib_object *old, double time)
{
	if (new->type != PHYLIB_ROLLING_BALL || old->type != PHYLIB_ROLLING_BALL)
	{

		return;
	}

	new->obj.rolling_ball.pos.x = old->obj.rolling_ball.pos.x + (old->obj.rolling_ball.vel.x * time) + (0.5 * old->obj.rolling_ball.acc.x * time * time);
	new->obj.rolling_ball.pos.y = old->obj.rolling_ball.pos.y + (old->obj.rolling_ball.vel.y * time) + (0.5 * old->obj.rolling_ball.acc.y * time * time);

	double xVel = old->obj.rolling_ball.vel.x + (old->obj.rolling_ball.acc.x * time);
	double yVel = old->obj.rolling_ball.vel.y + (old->obj.rolling_ball.acc.y * time);
	double xAcc = old->obj.rolling_ball.acc.x;
	double yAcc = old->obj.rolling_ball.acc.y;

	if (old->obj.rolling_ball.vel.x * xVel < 0)
	{
		xVel = 0.0;
		xAcc = 0.0;
	}

	if ((old->obj.rolling_ball.vel.y * yVel) < 0)
	{
		yVel = 0.0;
		yAcc = 0.0;
	}

	new->obj.rolling_ball.vel.x = xVel;
	new->obj.rolling_ball.vel.y = yVel;
	new->obj.rolling_ball.acc.x = xAcc;
	new->obj.rolling_ball.acc.y = yAcc;
}

// checking if ball stopped rolling
unsigned char phylib_stopped(phylib_object *object)
{
	double speed = phylib_length(object->obj.rolling_ball.vel);

	if (speed < PHYLIB_VEL_EPSILON)
	{
		object->type = PHYLIB_STILL_BALL; // changing type to still ball if stopped
		object->obj.still_ball.number = object->obj.rolling_ball.number;
		object->obj.still_ball.pos.x = object->obj.rolling_ball.pos.x;
		object->obj.still_ball.pos.y = object->obj.rolling_ball.pos.y;
		//  do not assume that the number, and x and y positions of the rolling ball will be automatically transferred to the still ball.

		return 1;
	}
	return 0;
}

// in case of collisions
void phylib_bounce(phylib_object **a, phylib_object **b)
{
	phylib_object *obj_a = *a;
	phylib_object *obj_b = *b;

	phylib_coord r_ab;
	phylib_coord v_rel;
	switch (obj_b->type)
	{
	case PHYLIB_HCUSHION:
		obj_a->obj.rolling_ball.vel.y = -obj_a->obj.rolling_ball.vel.y; // bounces back
		obj_a->obj.rolling_ball.acc.y = -obj_a->obj.rolling_ball.acc.y;
		break;

	case PHYLIB_VCUSHION:
		obj_a->obj.rolling_ball.vel.x = -obj_a->obj.rolling_ball.vel.x;
		obj_a->obj.rolling_ball.acc.x = -obj_a->obj.rolling_ball.acc.x;
		break;

	case PHYLIB_HOLE:
		free(*a); // ball falls off the table into hole
		*a = NULL;
		break;

	case PHYLIB_STILL_BALL:
		obj_b->type = PHYLIB_ROLLING_BALL;	 // becomes a rolling ball on collision
		obj_b->obj.rolling_ball.vel.x = 0.0; // set values
		obj_b->obj.rolling_ball.vel.y = 0.0;
		obj_b->obj.rolling_ball.acc.x = 0.0;
		obj_b->obj.rolling_ball.acc.y = 0.0;

	case PHYLIB_ROLLING_BALL: // check this function
		r_ab = phylib_sub(obj_a->obj.rolling_ball.pos, obj_b->obj.rolling_ball.pos);
		v_rel = phylib_sub(obj_a->obj.rolling_ball.vel, obj_b->obj.rolling_ball.vel);
		// Divide the x and y components of r_ab by the length of r_ab; call that a normal vector, n
		double length_r_ab = phylib_length(r_ab);
		phylib_coord n;
		n.x = r_ab.x / length_r_ab;
		n.y = r_ab.y / length_r_ab;
		double v_rel_n = phylib_dot_product(v_rel, n); // from this part specifically

		obj_a->obj.rolling_ball.vel.x -= (v_rel_n * n.x);
		obj_a->obj.rolling_ball.vel.y -= (v_rel_n * n.y);

		obj_b->obj.rolling_ball.vel.x += (v_rel_n * n.x);
		obj_b->obj.rolling_ball.vel.y += (v_rel_n * n.y);

		double speed_a = phylib_length(obj_a->obj.rolling_ball.vel);
		double speed_b = phylib_length(obj_b->obj.rolling_ball.vel);

		if (speed_a > PHYLIB_VEL_EPSILON)
		{

			obj_a->obj.rolling_ball.acc.x = ((-obj_a->obj.rolling_ball.vel.x) / speed_a * PHYLIB_DRAG);
			obj_a->obj.rolling_ball.acc.y = ((-obj_a->obj.rolling_ball.vel.y) / speed_a * PHYLIB_DRAG);
		}

		if (speed_b > PHYLIB_VEL_EPSILON)
		{

			obj_b->obj.rolling_ball.acc.x = ((-obj_b->obj.rolling_ball.vel.x) / speed_b * PHYLIB_DRAG);
			obj_b->obj.rolling_ball.acc.y = ((-obj_b->obj.rolling_ball.vel.y) / speed_b * PHYLIB_DRAG);
		}

		break;
	}
}

// counting number of rolling balls on the table
unsigned char phylib_rolling(phylib_table *t)
{

	unsigned char rollingCount = 0;

	for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++)
	{
		if (t->object[i] != NULL && t->object[i]->type == PHYLIB_ROLLING_BALL)
		{
			rollingCount++;
		}
	}
	return rollingCount;
}

phylib_table *phylib_segment(phylib_table *table)
{
	if (!phylib_rolling(table))
	{
		return NULL;
	}

	phylib_table *result = phylib_copy_table(table);
	if (!result)
	{
		return NULL;
	}

	for (double time = PHYLIB_SIM_RATE; time <= PHYLIB_MAX_TIME; time += PHYLIB_SIM_RATE)
	{
		// result->time += time;
		for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++)
		{
			if (result->object[i] != NULL && result->object[i]->type == PHYLIB_ROLLING_BALL)
			{
				// Simulate rolling for each rolling ball
				phylib_roll(result->object[i], result->object[i], PHYLIB_SIM_RATE);
			}
		}

		result->time += PHYLIB_SIM_RATE;
		for (int k = 0; k < PHYLIB_MAX_OBJECTS; k++)
		{
			// not null and is rolling
			if (result->object[k] != NULL && result->object[k]->type == PHYLIB_ROLLING_BALL)
			{
				// printf("[%d] is the rolling ball\n", k);
				unsigned char stopped = phylib_stopped(result->object[k]);
				if (stopped == 1) // this first or checking for collisions?
				{

					return result;
				}
				else
				{

					for (int j = 0; j < PHYLIB_MAX_OBJECTS; j++)
					{
						if (j != k && result->object[j] != NULL)
						{
							double distance = phylib_distance(result->object[k], result->object[j]);

							if (distance < 0.0)
							{
								// apply bounce function

								phylib_bounce(&result->object[k], &result->object[j]);
								return result;
							}
						}
					}
				}
			}
		}
		// result->time += PHYLIB_SIM_RATE;
	}
	return result;
}

char *phylib_object_string(phylib_object *object)
{
	static char string[80];
	if (object == NULL)
	{
		snprintf(string, 80, "NULL;");
		return string;
	}
	switch (object->type)
	{
	case PHYLIB_STILL_BALL:
		snprintf(string, 80,
				 "STILL_BALL (%d,%6.10lf,%6.10lf)",
				 object->obj.still_ball.number,
				 object->obj.still_ball.pos.x,
				 object->obj.still_ball.pos.y);
		break;
	case PHYLIB_ROLLING_BALL:
		snprintf(string, 80,
				 "ROLLING_BALL (%d,%6.10lf,%6.10lf,%6.10lf,%6.10lf,%6.10lf,%6.10lf)",
				 object->obj.rolling_ball.number,
				 object->obj.rolling_ball.pos.x,
				 object->obj.rolling_ball.pos.y,
				 object->obj.rolling_ball.vel.x,
				 object->obj.rolling_ball.vel.y,
				 object->obj.rolling_ball.acc.x,
				 object->obj.rolling_ball.acc.y);
		break;
	case PHYLIB_HOLE:
		snprintf(string, 80,
				 "HOLE (%6.10lf,%6.10lf)",
				 object->obj.hole.pos.x,
				 object->obj.hole.pos.y);
		break;
	case PHYLIB_HCUSHION:
		snprintf(string, 80,
				 "HCUSHION (%6.10lf)",
				 object->obj.hcushion.y);
		break;
	case PHYLIB_VCUSHION:
		snprintf(string, 80,
				 "VCUSHION (%6.10lf)",
				 object->obj.vcushion.x);
		break;
	}
	return string;
}
