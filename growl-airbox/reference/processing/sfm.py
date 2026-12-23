import pycolmap as pc,os
if os.path.exists('db.db'):os.remove('db.db')
ro=pc.ImageReaderOptions();ro.camera_model='SIMPLE_RADIAL';ro.camera_params='1860,724.5,1288,0'
eo=pc.FeatureExtractionOptions();eo.use_gpu=False;eo.sift.peak_threshold=0.002;eo.sift.max_num_features=12000;eo.num_threads=1;eo.sift.first_octave=0
pc.extract_features('db.db','img',camera_mode=pc.CameraMode.SINGLE,reader_options=ro,extraction_options=eo)
mo=pc.FeatureMatchingOptions();mo.use_gpu=False;mo.guided_matching=True;mo.sift.max_ratio=.85
pc.match_exhaustive('db.db',matching_options=mo)
po=pc.IncrementalPipelineOptions();po.min_model_size=3;po.min_num_matches=10;po.mapper.init_min_tri_angle=6;po.mapper.init_min_num_inliers=40;po.mapper.abs_pose_min_num_inliers=12;po.mapper.abs_pose_min_inlier_ratio=.15
m=pc.incremental_mapping('db.db','img','sp',options=po)
for k,r in m.items():
    print(k,r.summary());print([i.name for i in r.images.values() if i.has_pose],[c.params for c in r.cameras.values()])
