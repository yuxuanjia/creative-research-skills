import React from 'react';
import {AbsoluteFill, Composition, Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './timeline.json';

const Card: React.FC<{title: string}> = ({title}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const opacity = interpolate(frame, [0, fps / 4], [0.35, 1], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{background: '#102c2a', color: '#f2dec3', justifyContent: 'center',
    alignItems: 'center', font: '64px Georgia', padding: 96, textAlign: 'center'}}>
    <span style={{opacity}}>{title}</span>
  </AbsoluteFill>;
};

const Board = () => <AbsoluteFill>{plan.shots.map(shot =>
  <Sequence key={shot.start} name={shot.title} from={shot.start} durationInFrames={shot.frames}>
    <Card title={shot.title}/>
  </Sequence>
)}</AbsoluteFill>;

export const Storyboard = () => <Composition id="Storyboard" component={Board}
  width={1920} height={1080} fps={plan.fps} durationInFrames={plan.durationInFrames}/>;
