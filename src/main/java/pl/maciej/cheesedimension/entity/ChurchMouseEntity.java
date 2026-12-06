package pl.maciej.cheesedimension.entity;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.ai.goal.LookAroundGoal;
import net.minecraft.entity.ai.goal.LookAtEntityGoal;
import net.minecraft.entity.ai.goal.WanderAroundGoal;
import net.minecraft.entity.attribute.DefaultAttributeContainer;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.world.World;

/**
 * The Church Mouse ("Mysz Kościelna"), a mouse priest in a black cassock who lives in the Cathedral
 * of St. Gouda. Right-click him to hear a stern quote from the Bible aimed at sinners. The lines are
 * "dialogue.cheesedimension.church_mouse.1" to ".7"; after the last one the sermon starts again.
 */
public class ChurchMouseEntity extends TalkingNpcEntity {
	private static final int DIALOGUE_LINES = 7;

	public ChurchMouseEntity(EntityType<? extends ChurchMouseEntity> entityType, World world) {
		// A low, slow voice.
		super(entityType, world, "dialogue.cheesedimension.church_mouse", DIALOGUE_LINES, 1, 0.7f);
	}

	public static DefaultAttributeContainer.Builder createChurchMouseAttributes() {
		return MobEntity.createMobAttributes()
				.add(EntityAttributes.GENERIC_MAX_HEALTH, 20.0)
				.add(EntityAttributes.GENERIC_MOVEMENT_SPEED, 0.25);
	}

	@Override
	protected void initGoals() {
		goalSelector.add(1, new LookAtEntityGoal(this, PlayerEntity.class, 8.0f));
		// Slow, occasional walks around the altar.
		goalSelector.add(2, new WanderAroundGoal(this, 0.5, 240));
		goalSelector.add(3, new LookAroundGoal(this));
	}
}
