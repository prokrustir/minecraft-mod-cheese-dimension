package pl.maciej.cheesedimension;

import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.SpawnGroup;
import net.minecraft.entity.SpawnLocationTypes;
import net.minecraft.entity.SpawnRestriction;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.world.Heightmap;
import net.minecraft.entity.passive.IronGolemEntity;
import pl.maciej.cheesedimension.entity.CheeseGolemEntity;
import pl.maciej.cheesedimension.entity.ChristmasMouseEntity;
import pl.maciej.cheesedimension.entity.ChurchMouseEntity;
import pl.maciej.cheesedimension.entity.FireMouseEntity;
import pl.maciej.cheesedimension.entity.MoldyMouseEntity;
import pl.maciej.cheesedimension.entity.MouseEntity;
import pl.maciej.cheesedimension.entity.RatKingEntity;

public class ModEntities {
	public static final EntityType<MouseEntity> MOUSE = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("mouse"),
			EntityType.Builder.create(MouseEntity::new, SpawnGroup.CREATURE)
					.dimensions(0.4f, 0.3f)
					.maxTrackingRange(8)
					.build("mouse"));

	public static final EntityType<MoldyMouseEntity> MOLDY_MOUSE = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("moldy_mouse"),
			EntityType.Builder.create(MoldyMouseEntity::new, SpawnGroup.MONSTER)
					.dimensions(0.4f, 0.3f)
					.maxTrackingRange(8)
					.build("moldy_mouse"));

	public static final EntityType<FireMouseEntity> FIRE_MOUSE = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("fire_mouse"),
			EntityType.Builder.create(FireMouseEntity::new, SpawnGroup.MONSTER)
					.dimensions(0.4f, 0.3f)
					.makeFireImmune()
					.maxTrackingRange(8)
					.build("fire_mouse"));

	public static final EntityType<RatKingEntity> RAT_KING = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("rat_king"),
			EntityType.Builder.create(RatKingEntity::new, SpawnGroup.MISC)
					.dimensions(0.6f, 1.8f)
					.maxTrackingRange(10)
					.build("rat_king"));

	public static final EntityType<ChristmasMouseEntity> ELF_MOUSE = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("elf_mouse"),
			EntityType.Builder.create(ChristmasMouseEntity::new, SpawnGroup.MISC)
					.dimensions(0.5f, 1.5f)
					.maxTrackingRange(10)
					.build("elf_mouse"));

	public static final EntityType<ChristmasMouseEntity> CHRISTMAS_MOUSE = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("christmas_mouse"),
			EntityType.Builder.create(ChristmasMouseEntity::new, SpawnGroup.MISC)
					.dimensions(0.5f, 1.5f)
					.maxTrackingRange(10)
					.build("christmas_mouse"));

	public static final EntityType<ChurchMouseEntity> CHURCH_MOUSE = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("church_mouse"),
			EntityType.Builder.create(ChurchMouseEntity::new, SpawnGroup.MISC)
					.dimensions(0.5f, 1.5f)
					.maxTrackingRange(10)
					.build("church_mouse"));

	public static final EntityType<CheeseGolemEntity> CHEESE_GOLEM = Registry.register(
			Registries.ENTITY_TYPE,
			CheeseDimensionMod.id("cheese_golem"),
			EntityType.Builder.create(CheeseGolemEntity::new, SpawnGroup.MISC)
					.dimensions(1.4f, 2.7f)
					.maxTrackingRange(10)
					.build("cheese_golem"));

	public static void register() {
		FabricDefaultAttributeRegistry.register(CHEESE_GOLEM, IronGolemEntity.createIronGolemAttributes());
		FabricDefaultAttributeRegistry.register(RAT_KING, RatKingEntity.createRatKingAttributes());
		FabricDefaultAttributeRegistry.register(ELF_MOUSE, ChristmasMouseEntity.createChristmasMouseAttributes());
		FabricDefaultAttributeRegistry.register(CHRISTMAS_MOUSE, ChristmasMouseEntity.createChristmasMouseAttributes());
		FabricDefaultAttributeRegistry.register(CHURCH_MOUSE, ChurchMouseEntity.createChurchMouseAttributes());
		FabricDefaultAttributeRegistry.register(MOUSE, MouseEntity.createMouseAttributes());
		FabricDefaultAttributeRegistry.register(MOLDY_MOUSE, MoldyMouseEntity.createMoldyMouseAttributes());
		FabricDefaultAttributeRegistry.register(FIRE_MOUSE, FireMouseEntity.createFireMouseAttributes());
		SpawnRestriction.register(
				MOUSE,
				SpawnLocationTypes.ON_GROUND,
				Heightmap.Type.MOTION_BLOCKING_NO_LEAVES,
				MouseEntity::canSpawnOnCheese);
	}

	private ModEntities() {
	}
}
